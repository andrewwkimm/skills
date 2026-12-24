#!/usr/bin/env python3
"""Proxy style features for human vs. generated prose. Regex-level; no parser."""
import re, sys, glob, os, statistics as st, json

SUBORD_OPEN = r"^(Because|When|If|Although|Though|After|Before|Since|While|As|Once|Unless|With|Without|For|To|On|In|At|By|During|Even|Given|Despite|Until|Whether|Where)\b"
NOMINAL = re.compile(r"\b\w{4,}(tion|tions|sion|sions|ment|ments|ness|ity|ities|ance|ence|ances|ences)\b", re.I)
CONTRACTION = re.compile(r"\b\w+'(t|s|re|ve|ll|d|m)\b")
FIRST = re.compile(r"\b(I|I'm|I've|I'd|I'll|me|my|we|we're|we've|our|us)\b")

def clean(t):
    t = re.sub(r"^---.*?---\s*", "", t, flags=re.S)
    t = re.sub(r"```.*?```", " ", t, flags=re.S)
    t = re.sub(r"^\s*#+ .*$", "", t, flags=re.M)             # headings
    t = re.sub(r"^\s*\|.*\|\s*$", "", t, flags=re.M)         # table rows
    t = re.sub(r"^\s*[-*] ", "", t, flags=re.M)              # bullets -> sentences
    t = re.sub(r"^\s*\d+\. ", "", t, flags=re.M)
    t = re.sub(r"\*\*|`|_", "", t)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    t = re.sub(r"https?://\S+", "URL", t)
    return t

def paragraphs(t):
    return [p.strip() for p in re.split(r"\n\s*\n", t) if len(p.split()) >= 3]

def sentences(p):
    p = re.sub(r"\b(e\.g|i\.e|vs|etc|Dr|Mr|Ms|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec|No|St)\.", lambda m: m.group(0).replace(".", "<DOT>"), p)
    p = re.sub(r"(\d)\.(\d)", r"\1<DOT>\2", p)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\"'(])", p.replace("\n", " "))
    return [s.replace("<DOT>", ".").strip() for s in parts if len(s.split()) >= 2]

def mtld(words, thr=0.72):
    def run(ws):
        factors, types, n = 0, set(), 0
        for w in ws:
            types.add(w); n += 1
            if len(types) / n <= thr:
                factors += 1; types, n = set(), 0
        if n: factors += (1 - len(types) / n) / (1 - thr) if n else 0
        return len(ws) / factors if factors else float("nan")
    ws = [w.lower() for w in words]
    return (run(ws) + run(ws[::-1])) / 2

def features(text):
    t = clean(text)
    paras = paragraphs(t)
    sents = [s for p in paras for s in sentences(p)]
    words = re.findall(r"[A-Za-z][A-Za-z'’-]*", t)
    nw, ns = len(words), len(sents)
    if ns < 3 or nw < 50:
        return None
    lens = [len(s.split()) for s in sents]
    per100s = lambda c: 100 * c / ns
    per100w = lambda c: 100 * c / nw
    cnt = lambda pat, flags=0: sum(len(re.findall(pat, s, flags)) for s in sents)
    loose = sum(1 for s in sents if s.count(",") == 1 and re.search(r", (so|and|but|which|while|yet) ", s))
    one_join_two_fact = loose
    spp = [len(sentences(p)) for p in paras]
    f = {
        "words": nw, "sents": ns,
        "sent_mean": st.mean(lens), "sent_sd": st.pstdev(lens),
        "sent_cv": st.pstdev(lens) / st.mean(lens),
        "pct_le8": per100s(sum(1 for l in lens if l <= 8)),
        "pct_ge30": per100s(sum(1 for l in lens if l >= 30)),
        "para_sents_mean": st.mean(spp), "para_sents_sd": st.pstdev(spp),
        "commas_100w": per100w(t.count(",")),
        "comma_so_100s": per100s(cnt(r", so\b")),
        "comma_which_100s": per100s(cnt(r", which\b")),
        "comma_and_100s": per100s(cnt(r", and\b")),
        "comma_but_100s": per100s(cnt(r", but\b")),
        "because_100s": per100s(cnt(r"\bbecause\b", re.I)),
        "since_while_100s": per100s(cnt(r"\b(since|while)\b", re.I)),
        "loose_2clause_pct": per100s(loose),
        "subord_open_pct": per100s(sum(1 for s in sents if re.match(SUBORD_OPEN, s))),
        "participial_100s": per100s(cnt(r"(,|^) ?\w+ing\b") ),
        "nominal_100w": per100w(len(NOMINAL.findall(t))),
        "triads_100s": per100s(cnt(r"\b\w+, \w+(?: \w+)?,? (and|or) \w+")),
        "contractions_100w": per100w(len(CONTRACTION.findall(t))),
        "first_person_100w": per100w(len(FIRST.findall(t))),
        "semicolon_100s": per100s(t.count(";")),
        "colon_100s": per100s(cnt(r":")),
        "parens_100s": per100s(cnt(r"\(")),
        "mtld": mtld(words),
    }
    return f

def main(paths, label=None):
    rows = []
    for p in paths:
        f = features(open(p).read())
        if f:
            f["file"] = os.path.basename(p); rows.append(f)
    return rows

if __name__ == "__main__":
    rows = main(sys.argv[1:])
    print(json.dumps(rows, indent=1))
