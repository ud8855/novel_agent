import os
os.environ["DEEPSEEK_API_KEY"] = "sk-"   # 或 OPENAI_API_KEY

import sys
sys.path.insert(0, ".")
from novel_agent.cli import main

sys.argv = [
    "novel-agent", "init", "我的第一本小说",
    "--brief", "一个普通高中生意外获得时间回溯能力，在一次次重来中揭开城市背后的秘密",
    "--chapters", "20",
    "--volumes", "2",
]
main()