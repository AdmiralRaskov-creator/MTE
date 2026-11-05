"""Incrusta el banco de ítems (y las duraciones reales de los audios) en la página.

Uso: python -I tools/build_page.py --manifest audio/manifest.json --out index.html
"""
import argparse, json, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import bank


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--version", default="2026-11-05")
    ap.add_argument("--standalone", help="además, versión con <!doctype> para abrirla fuera de claude.ai")
    args = ap.parse_args()
    bank.check()
    man = json.load(open(args.manifest))
    clips, levels = [], {}
    for c in bank.CLIPS:
        m = man[c["id"]]
        clips.append({
            "id": c["id"], "level": c["level"], "context": c["context"], "seconds": m["seconds"],
            "turns": [{"spk": t["spk"], "text": t["text"]} for t in c["turns"]],
            "questions": [{k: q[k] for k in ("q", "opts", "ans", "skill", "key", "why")} | {"ordered": bool(q.get("ordered"))}
                          for q in c["questions"]],
        })
        lv = levels.setdefault(c["level"], {"words": 0, "content": 0.0, "secs": []})
        lv["words"] += m["words"]
        lv["content"] += m["words"] * 60 / m["wpm"]
        lv["secs"].append(m["seconds"])
    info = {l: {"wpm": round(v["words"] * 60 / v["content"]), "minSec": round(min(v["secs"])), "maxSec": round(max(v["secs"]))}
            for l, v in levels.items()}
    data = {"version": args.version, "levels": info, "clips": clips}
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    page = open(os.path.join(HERE, "page.html"), encoding="utf-8").read()
    assert "__BANK__" in page
    body = page.replace("__BANK__", payload)
    open(args.out, "w", encoding="utf-8").write(body)
    print("niveles:", info)
    print("escrito", args.out, os.path.getsize(args.out), "bytes")
    if args.standalone:
        head = ('<!doctype html><html lang="es"><head><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
                '<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}'
                'body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style></head><body>')
        open(args.standalone, "w", encoding="utf-8").write(head + body + "</body></html>")
        print("escrito", args.standalone)


if __name__ == "__main__":
    main()
