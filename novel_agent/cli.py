import argparse
from .orchestrator import NovelAgent


def main():
    p = argparse.ArgumentParser(prog="novel-agent", description="AI 小说创作 Agent")
    sub = p.add_subparsers(dest="cmd", required=True)

    pi = sub.add_parser("init")
    pi.add_argument("title")
    pi.add_argument("--brief", required=True)
    pi.add_argument("--chapters", type=int, default=30)
    pi.add_argument("--volumes", type=int, default=3)
    pi.add_argument("--root", default="projects")

    pw = sub.add_parser("write")
    pw.add_argument("title")
    pw.add_argument("--from", dest="start", type=int, default=1)
    pw.add_argument("--to", dest="end", type=int, default=None)
    pw.add_argument("--words", type=int, default=2500)
    pw.add_argument("--overwrite", action="store_true")
    pw.add_argument("--instruction", default="")
    pw.add_argument("--root", default="projects")

    for name in ("status", "audit", "timeline", "glossary",
                 "numbers", "history"):
        sp = sub.add_parser(name)
        sp.add_argument("title")
        if name == "history":
            sp.add_argument("--limit", type=int, default=50)
        sp.add_argument("--root", default="projects")

    ps = sub.add_parser("pace")
    ps.add_argument("title")
    ps.add_argument("--limit", type=int, default=20)
    ps.add_argument("--root", default="projects")

    pr = sub.add_parser("review")
    pr.add_argument("title")
    pr.add_argument("--chapter", type=int, default=None)
    pr.add_argument("--root", default="projects")

    proll = sub.add_parser("rollback")
    proll.add_argument("title")
    proll.add_argument("--to", required=True)
    proll.add_argument("--root", default="projects")

    pd = sub.add_parser("diff")
    pd.add_argument("title")
    pd.add_argument("--target", required=True)
    pd.add_argument("--root", default="projects")

    pm = sub.add_parser("memory")
    pm.add_argument("title")
    pm.add_argument("--query", default="")
    pm.add_argument("--k", type=int, default=10)
    pm.add_argument("--list", action="store_true")
    pm.add_argument("--pinned", action="store_true")
    pm.add_argument("--chapter", type=int, default=None)
    pm.add_argument("--root", default="projects")

    pkn = sub.add_parser("knowledge")
    pkn.add_argument("title")
    pkn.add_argument("--character", default="")
    pkn.add_argument("--root", default="projects")

    pmn = sub.add_parser("mentions")
    pmn.add_argument("title")
    pmn.add_argument("--chapter", type=int, default=None)
    pmn.add_argument("--root", default="projects")

    pch = sub.add_parser("character")
    pch.add_argument("title")
    pch.add_argument("--id", required=True)
    pch.add_argument("--root", default="projects")

    psc = sub.add_parser("scene")
    psc.add_argument("title")
    psc.add_argument("--id", default="")
    psc.add_argument("--root", default="projects")

    ppr = sub.add_parser("prop")
    ppr.add_argument("title")
    ppr.add_argument("--id", default="")
    ppr.add_argument("--root", default="projects")

    pmap = sub.add_parser("map")
    pmap.add_argument("title")
    pmap.add_argument("--node", default="")
    pmap.add_argument("--full", action="store_true")
    pmap.add_argument("--root", default="projects")

    pe = sub.add_parser("export")
    pe.add_argument("title")
    pe.add_argument("--format", default="md",
                    choices=["md", "txt", "epub", "docx", "json"])
    pe.add_argument("--by-volume", action="store_true")
    pe.add_argument("--bundle", action="store_true")
    pe.add_argument("--root", default="projects")

    pim = sub.add_parser("import")
    pim.add_argument("title")
    pim.add_argument("--bundle", default="")
    pim.add_argument("--chapters", default="")
    pim.add_argument("--root", default="projects")

    pst = sub.add_parser("stats")
    pst.add_argument("title")
    pst.add_argument("--root", default="projects")

    prv = sub.add_parser("revise")
    prv.add_argument("title")
    prv.add_argument("--from", dest="start", type=int, required=True)
    prv.add_argument("--to", dest="end", type=int, required=True)
    prv.add_argument("--instruction", default="")
    prv.add_argument("--root", default="projects")

    pui = sub.add_parser("ui", help="启动图形界面")
    pui.add_argument("--root", default="projects")

    args = p.parse_args()

    if args.cmd == "init":
        NovelAgent(args.title, args.root).bootstrap(
            args.brief, args.chapters, args.volumes)
    elif args.cmd == "write":
        a = NovelAgent(args.title, args.root)
        total = sum(len(v.chapters) for v in a.outline())
        end = args.end or total
        if args.instruction:
            for i in range(args.start, end + 1):
                a.write_chapter(i, args.words, overwrite=args.overwrite,
                                instruction=args.instruction)
        else:
            a.write_range(args.start, end, args.words, overwrite=args.overwrite)
    elif args.cmd == "status":
        NovelAgent(args.title, args.root).status()
    elif args.cmd == "review":
        NovelAgent(args.title, args.root).review(args.chapter)
    elif args.cmd == "audit":
        NovelAgent(args.title, args.root).audit()
    elif args.cmd == "pace":
        NovelAgent(args.title, args.root).pace(args.limit)
    elif args.cmd == "history":
        NovelAgent(args.title, args.root).history(args.limit)
    elif args.cmd == "rollback":
        NovelAgent(args.title, args.root).rollback(args.to)
    elif args.cmd == "diff":
        NovelAgent(args.title, args.root).diff(args.target)
    elif args.cmd == "memory":
        NovelAgent(args.title, args.root).memory_view(
            query=args.query, k=args.k, list_all=args.list,
            pinned_only=args.pinned, chapter=args.chapter)
    elif args.cmd == "timeline":
        NovelAgent(args.title, args.root).timeline_view()
    elif args.cmd == "knowledge":
        NovelAgent(args.title, args.root).knowledge_view(args.character or None)
    elif args.cmd == "glossary":
        NovelAgent(args.title, args.root).glossary_view()
    elif args.cmd == "numbers":
        NovelAgent(args.title, args.root).numbers_view()
    elif args.cmd == "mentions":
        NovelAgent(args.title, args.root).mentions_view(args.chapter)
    elif args.cmd == "character":
        NovelAgent(args.title, args.root).character_view(args.id)
    elif args.cmd == "scene":
        NovelAgent(args.title, args.root).scene_view(args.id or None)
    elif args.cmd == "prop":
        NovelAgent(args.title, args.root).prop_view(args.id or None)
    elif args.cmd == "map":
        NovelAgent(args.title, args.root).map_view(
            node=args.node or None, full=args.full)
    elif args.cmd == "export":
        a = NovelAgent(args.title, args.root)
        if args.bundle:
            a.export_bundle()
        else:
            a.export(fmt=args.format, by_volume=args.by_volume)
    elif args.cmd == "import":
        a = NovelAgent(args.title, args.root)
        if args.bundle:
            a.import_bundle(args.bundle)
        if args.chapters:
            a.import_chapters(args.chapters)
    elif args.cmd == "stats":
        NovelAgent(args.title, args.root).stats()
    elif args.cmd == "revise":
        NovelAgent(args.title, args.root).revise(
            args.start, args.end, args.instruction)
    elif args.cmd == "ui":
        from .ui import launch_ui
        launch_ui(args.root)


if __name__ == "__main__":
    main()