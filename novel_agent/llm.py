import os
import json
import urllib.request
from pathlib import Path
from typing import List, Optional, Dict


DEFAULT_PROVIDERS = [
    {
        "name": "openai",
        "type": "openai",
        "base_url": "https://api.openai.com/v1",
        "model": "gpt-4o-mini",
        "api_key_env": "OPENAI_API_KEY",
    },
    {
        "name": "deepseek",
        "type": "openai",
        "base_url": "https://api.deepseek.com/v1",
        "model": "deepseek-chat",
        "api_key_env": "DEEPSEEK_API_KEY",
    },
    {
        "name": "moonshot",
        "type": "openai",
        "base_url": "https://api.moonshot.cn/v1",
        "model": "moonshot-v1-8k",
        "api_key_env": "MOONSHOT_API_KEY",
    },
]


class LLMProvider:
    def __init__(self, config: Dict):
        self.name = config.get("name", "unnamed")
        self.type = config.get("type", "openai")
        self.base_url = config.get("base_url", "https://api.openai.com/v1")
        self.model = config.get("model", "gpt-4o-mini")
        self.api_key_env = config.get("api_key_env", self.name.upper() + "_API_KEY")
        self.api_key = config.get("api_key", "") or os.getenv(self.api_key_env, "")

    @property
    def available(self) -> bool:
        return bool(self.api_key)

    def chat(self, system: str, user: str, temperature: float = 0.8) -> str:
        if not self.available:
            raise RuntimeError(
                f"Provider '{self.name}' 没有 API Key（环境变量 {self.api_key_env}）"
            )
        if self.type == "openai":
            return self._chat_openai(system, user, temperature)
        raise NotImplementedError(f"不支持的 provider 类型：{self.type}")

    def _chat_openai(self, system: str, user: str, temperature: float) -> str:
        payload = {
            "model": self.model,
            "temperature": temperature,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
        }
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}",
        }
        req = urllib.request.Request(
            self.base_url.rstrip("/") + "/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers=headers,
        )
        with urllib.request.urlopen(req, timeout=180) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return data["choices"][0]["message"]["content"]


class ProviderManager:
    def __init__(self, config_path: str = "providers.json"):
        self.config_path = Path(config_path)
        self.providers: List[LLMProvider] = []
        self.active_name: str = ""
        self.load()

    def load(self) -> None:
        if self.config_path.exists():
            with open(self.config_path, encoding="utf-8") as f:
                data = json.load(f)
        else:
            data = {"providers": DEFAULT_PROVIDERS, "active": DEFAULT_PROVIDERS[0]["name"]}
            self._write_default(data)
        self.providers = [LLMProvider(p) for p in data.get("providers", [])]
        self.active_name = data.get("active", "")
        if not self.active_name and self.providers:
            self.active_name = self.providers[0].name

    def _write_default(self, data: Dict) -> None:
        try:
            with open(self.config_path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception:
            pass

    def save(self) -> None:
        data = {
            "active": self.active_name,
            "providers": [
                {
                    "name": p.name,
                    "type": p.type,
                    "base_url": p.base_url,
                    "model": p.model,
                    "api_key_env": p.api_key_env,
                }
                for p in self.providers
            ],
        }
        with open(self.config_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def get_active(self) -> Optional[LLMProvider]:
        for p in self.providers:
            if p.name == self.active_name and p.available:
                return p
        for p in self.providers:
            if p.available:
                return p
        return None

    def set_active(self, name: str) -> bool:
        if any(p.name == name for p in self.providers):
            self.active_name = name
            self.save()
            return True
        return False

    def list_available(self) -> List[LLMProvider]:
        return [p for p in self.providers if p.available]

    def list_all(self) -> List[LLMProvider]:
        return list(self.providers)

    def add_provider(self, config: Dict) -> None:
        self.providers.append(LLMProvider(config))
        self.save()

    def remove_provider(self, name: str) -> None:
        self.providers = [p for p in self.providers if p.name != name]
        if self.active_name == name and self.providers:
            self.active_name = self.providers[0].name
        self.save()


class LLM:
    def __init__(self, manager: Optional[ProviderManager] = None,
                 config_path: str = "providers.json"):
        self.manager = manager or ProviderManager(config_path)

    @property
    def mock(self) -> bool:
        return self.manager.get_active() is None

    def chat(self, system: str, user: str, temperature: float = 0.8) -> str:
        primary = self.manager.get_active()
        if primary is None:
            raise RuntimeError("mock mode - 没有可用的 AI provider")
        errors = []
        candidates = [primary] + [
            p for p in self.manager.list_available()
            if p.name != primary.name
        ]
        for p in candidates:
            try:
                return p.chat(system, user, temperature)
            except Exception as e:
                errors.append(f"{p.name}: {e}")
        raise RuntimeError("所有 provider 都失败：" + "; ".join(errors))