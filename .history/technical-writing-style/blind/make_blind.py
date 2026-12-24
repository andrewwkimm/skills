#!/usr/bin/env python3
"""Builds a side-by-side blind comparison page from two sets of drafts.

usage: make_blind.py OUT.html LABEL_A_DIR LABEL_B_DIR [--title TEXT] [--key KEYFILE]

Each directory holds one Markdown draft per prompt with the same file names. The
two drafts for each prompt are shuffled into columns A and B. The key is written to
KEYFILE (default: OUT.html with a .key.txt suffix), which should stay out of the
repository until the owner has picked.
"""
import html, os, re, secrets, sys


def md_to_html(md):
    out, i, lines = [], 0, md.strip().splitlines()
    def inline(s):
        s = html.escape(s)
        s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
        s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
        s = re.sub(r"(?<![\w\"=])(https?://[^\s<]+)", r'<a href="\1">\1</a>', s)
        return s
    while i < len(lines):
        l = lines[i]
        if not l.strip():
            i += 1; continue
        m = re.match(r"^(#+)\s+(.*)", l)
        if m:
            n = min(len(m.group(1)) + 2, 6)
            out.append(f"<h{n}>{inline(m.group(2))}</h{n}>"); i += 1; continue
        if l.strip().startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            out.append("<table>" + "".join(
                "<tr>" + "".join(f"<{'th' if r == 0 else 'td'}>{inline(c)}</{'th' if r == 0 else 'td'}>" for c in row) + "</tr>"
                for r, row in enumerate(rows)) + "</table>")
            continue
        if re.match(r"^\s*([-*]|\d+\.)\s", l):
            tag = "ol" if re.match(r"^\s*\d+\.", l) else "ul"
            items = []
            while i < len(lines) and re.match(r"^\s*([-*]|\d+\.)\s", lines[i]):
                items.append(re.sub(r"^\s*([-*]|\d+\.)\s", "", lines[i])); i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
            continue
        para = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#+\s|\s*([-*]|\d+\.)\s|\s*\|)", lines[i]):
            para.append(lines[i]); i += 1
        out.append("<p>" + inline(" ".join(para)) + "</p>")
    return "\n".join(out)


CSS = """
body{font:15px/1.5 Georgia,serif;max-width:1500px;margin:2em auto;padding:0 1em;color:#222}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:2em;margin:1.5em 0 3em;border-top:3px solid #333;padding-top:1em}
.col{border:1px solid #ccc;padding:0 1.2em 1em;background:#fafafa}
.col h2{font:bold 14px sans-serif;letter-spacing:.1em;color:#666;margin:.8em 0}
h3,h4,h5,h6{margin:1em 0 .3em}
table{border-collapse:collapse;margin:.6em 0;font-size:14px}td,th{border:1px solid #bbb;padding:3px 8px;text-align:left}
code{font:13px/1 Menlo,monospace;background:#eee;padding:1px 3px}
.pick{font:14px sans-serif;margin:.5em 0 0}.pick input{margin-right:.4em}
textarea{width:100%;font:13px sans-serif;min-height:3em}
"""


def main():
    args = sys.argv[1:]
    title = "Blind comparison"
    keyfile = None
    if "--title" in args:
        k = args.index("--title"); title = args[k + 1]; del args[k:k + 2]
    if "--key" in args:
        k = args.index("--key"); keyfile = args[k + 1]; del args[k:k + 2]
    out, da, db = args
    keyfile = keyfile or re.sub(r"\.html$", "", out) + ".key.txt"
    names = sorted(f for f in os.listdir(da) if f.endswith(".md") and os.path.exists(os.path.join(db, f)))
    rng = secrets.SystemRandom()
    parts = [f"<!doctype html><meta charset=utf-8><title>{html.escape(title)}</title><style>{CSS}</style>",
             f"<h1>{html.escape(title)}</h1><p>For each prompt pick A, B, or tie, and note anything that jumps out. Labels are shuffled per prompt.</p>"]
    key = []
    for n, name in enumerate(names, 1):
        pid = f"P{n}"
        pair = [("A_set", open(os.path.join(da, name)).read()), ("B_set", open(os.path.join(db, name)).read())]
        rng.shuffle(pair)
        parts.append(f'<div class="pair"><div style="grid-column:1/3"><h2>{pid}. {html.escape(name)}</h2></div>')
        for label, (which, text) in zip("AB", pair):
            parts.append(f'<div class="col"><h2>{pid}-{label}</h2>{md_to_html(text)}</div>')
            key.append(f"{pid}-{label} = {which} ({da if which == 'A_set' else db})")
        parts.append(f'<div style="grid-column:1/3" class="pick">Pick: <label><input type=radio name={pid}>A</label> <label><input type=radio name={pid}>B</label> <label><input type=radio name={pid}>tie</label><textarea placeholder="notes"></textarea></div></div>')
    open(out, "w").write("\n".join(parts))
    open(keyfile, "w").write("\n".join(key) + "\n")
    print(f"wrote {out}; key in {keyfile}")


if __name__ == "__main__":
    main()
