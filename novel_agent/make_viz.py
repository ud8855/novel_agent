import sys
from pathlib import Path

current_dir = Path(__file__).resolve().parent
parent_dir = current_dir.parent

for p in (str(parent_dir), str(current_dir)):
    if p not in sys.path:
        sys.path.insert(0, p)

try:
    from novel_agent.visualize import generate_html
except ImportError:
    from visualize import generate_html


TITLE = "我的第一本小说"


def find_root():
    candidates = [
        current_dir / "projects" / TITLE,
        parent_dir / "projects" / TITLE,
        current_dir / TITLE,
        parent_dir / TITLE,
    ]
    for c in candidates:
        if c.exists():
            return c.parent

    # 再扫描 projects 目录
    for base in (current_dir, parent_dir):
        proj_root = base / "projects"
        if proj_root.exists():
            subs = [d for d in proj_root.iterdir() if d.is_dir()]
            if subs:
                print("未找到指定书名，改用项目：", subs[0].name)
                return proj_root

    raise FileNotFoundError("找不到 projects 目录，请确认已运行过 init")


root = find_root()
path = generate_html(TITLE, root=str(root))
print("已生成：", path)

try:
    import webbrowser
    webbrowser.open("file://" + str(Path(path).resolve()))
    print("已尝试在浏览器打开")
except Exception as e:
    print("自动打开失败：", e)
    print("请去文件 App 手动打开：", path)