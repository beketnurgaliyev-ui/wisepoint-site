#!/usr/bin/env python3
"""Перенос главной страницы на другие языки.

dump:   python3 tools/i18n.py dump                 -> нумерованный список строк русской главной
apply:  python3 tools/i18n.py apply en tools/i18n/en.json  -> src/pages/en/index.html
Строки в JSON идут в том же порядке, что и в dump; null оставляет строку как есть.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "pages" / "ru" / "index.html"
ATTRS = ("alt", "aria-label", "data-topic", "data-dialog-title")


def source_body():
    raw = SRC.read_text("utf-8")
    m = re.match(r"\s*<!--META\s*(\{.*?\})\s*-->", raw, re.S)
    body = raw[m.end():]
    # Блоки, которые есть только в русской версии (ведут на русские страницы)
    body = re.sub(r"\s*<a class=\"service-link\".*?</a>", "", body, flags=re.S)
    body = re.sub(r"\s*<section class=\"ebrd-strip[^\"]*\".*?</section>", "", body, flags=re.S)
    body = re.sub(r"\s*<p style=\"margin-top:30px\"><a class=\"text-link\" href=\"/o-kompanii/\">.*?</p>", "", body, flags=re.S)
    return body


def pieces(body):
    """Делит HTML на куски: ('tag'|'text'|'attr', значение)."""
    out = []
    for part in re.split(r"(<[^>]+>)", body):
        if not part:
            continue
        if part.startswith("<"):
            pos = 0
            for am in re.finditer(r'\b(%s)="([^"]*)"' % "|".join(ATTRS), part):
                out.append(("tag", part[pos:am.start(2)]))
                out.append(("attr", am.group(2)))
                pos = am.end(2)
            out.append(("tag", part[pos:]))
        elif part.strip():
            lead = part[:len(part) - len(part.lstrip())]
            trail = part[len(part.rstrip()):]
            out.append(("tag", lead))
            out.append(("text", part.strip()))
            out.append(("tag", trail))
        else:
            out.append(("tag", part))
    return out


def main():
    mode = sys.argv[1]
    ps = pieces(source_body())
    strings = [v for k, v in ps if k != "tag"]
    if mode == "dump":
        for i, s in enumerate(strings):
            print(f"{i}\t{re.sub(chr(10) + r'\s*', ' ', s)}")
        return
    lang, path = sys.argv[2], Path(sys.argv[3])
    data = json.loads(path.read_text("utf-8"))
    tr = data["strings"]
    if len(tr) != len(strings):
        raise SystemExit(f"Ожидалось строк: {len(strings)}, получено: {len(tr)}")
    out, i = [], 0
    for kind, value in ps:
        if kind == "tag":
            out.append(value)
        else:
            out.append(value if tr[i] is None else tr[i])
            i += 1
    meta = json.dumps(data["meta"], ensure_ascii=False, indent=2)
    target = ROOT / "src" / "pages" / lang / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(f"<!--META {meta} -->\n" + "".join(out).strip() + "\n", "utf-8")
    print("written", target.relative_to(ROOT), len(tr), "strings")


main()
