"""Builds the static site: python3 tools/build.py  ->  alexander/index.html, ash/index.html"""
import json, html, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from plans import PLANS, YT  # noqa: E402
from timing import session_min  # noqa: E402

SYNC = json.loads((pathlib.Path(__file__).parent / "sync.json").read_text())
WARMUP = {"alexander": 10, "ash": 8}

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = (pathlib.Path(__file__).parent / "page.html").read_text()

for p in PLANS:
    for wk in p["weeks"]:
        for d in wk["days"]:
            if d["type"] == "lift":
                short = d["title"].startswith("Glute activation")
                d["mins"] = session_min(d["ex"], 5 if short else WARMUP[p["slug"]])
    data = json.dumps({**p, "yt": YT, "sync": SYNC}, ensure_ascii=False).replace("</", "<\\/")
    out = (TEMPLATE
           .replace("{{TITLE}}", html.escape(p["title"]))
           .replace("{{LEDE}}", html.escape(p["lede"]))
           .replace("{{COLOR}}", p["color"])
           .replace("{{DATA}}", data))
    d = ROOT / p["slug"]
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(out)
    print("wrote", d / "index.html")
