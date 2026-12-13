#!/usr/bin/env python3
"""Search and check the POI Category Reference List (references/category_reference_list.tsv).

The list was OCR'd from screenshots of the TELUS Category Reference List (13 Dec 2026).
Rows with a NOTE are less certain: check them in the live list before typing them in "Other".

Commands
  search WORD [WORD ...] [--names]      rows whose raw name, display name or description contain every word
  show RAW [--children] [--depth N] [--names]
                                one category (raw name with dots), plus its children if asked
                                (--depth 1 = direct children only; --names = raw names without descriptions)
  check --primary RAW CAND ...  check a planned answer: exists? note? description; and the rules
                                "no primary or ancestor of primary", "no parent together with child",
                                "at most 10"
Raw names may be written with dots or arrows: "travel_and_leisure.climbing_gym" or
"travel and leisure -> climbing gym" (spaces become underscores, arrows become dots).
"""
import csv, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIST = os.path.join(HERE, "..", "references", "category_reference_list.tsv")


def load():
    with open(LIST, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def norm(raw):
    raw = raw.strip().lower()
    raw = re.sub(r"\s*(->|→|➡|➞|>)\s*", ".", raw)
    raw = re.sub(r"\s+", "_", raw)
    return raw.strip(".")


def dnu(r):
    return "do not use" in r["description"].lower()[:40]


def fmt(r, indent="", names=False):
    flag = "  !! DO NOT USE" if dnu(r) else ""
    flag += "  (NOTE)" if r["note"] else ""
    if names:
        return f"{indent}{r['raw']}  [{r['name']}]{flag}"
    out = f"{indent}{r['raw']}  [{r['name']}]\n{indent}    {r['description'] or '(no description captured)'}"
    if r["note"]:
        out += f"\n{indent}    NOTE: {r['note']}"
    if dnu(r):
        out += f"\n{indent}    !! The description marks this category DO NOT USE. Never pick it."
    return out


def search(rows, words, names=False):
    ws = [w.lower() for w in words]
    def hay(r): return (r["raw"].replace("_", " ") + " " + r["raw"] + " " + r["name"] + " " + r["description"]).lower()
    hits = [r for r in rows if all(w in hay(r) for w in ws)]
    def score(r):
        head = (r["raw"].replace("_", " ") + " " + r["name"]).lower()
        return (-sum(w in head for w in ws), r["raw"].count("."), r["raw"])
    hits.sort(key=score)
    for r in hits[:40]:
        print(fmt(r, names=names))
    print(f"-- {len(hits)} match(es){', first 40 shown' if len(hits) > 40 else ''}")


def show(rows, raw, children, depth=None, names=False):
    raw = norm(raw)
    by = {r["raw"]: r for r in rows}
    if raw in by:
        print(fmt(by[raw]))
    else:
        print(f"NOT IN LIST: {raw}")
        close = [r for r in rows if r["raw"].split(".")[-1] == raw.split(".")[-1]]
        for r in close[:10]:
            print("  same last level:", r["raw"])
    if children:
        kids = [r for r in rows if r["raw"].startswith(raw + ".")
                and (depth is None or r["raw"].count(".") - raw.count(".") <= depth)]
        for r in kids:
            print(fmt(r, "  " * (r["raw"].count(".") - raw.count(".")), names))
        print(f"-- {len(kids)} child categor{'y' if len(kids) == 1 else 'ies'}")


def check(rows, primary, cands):
    by = {r["raw"]: r for r in rows}
    primary = norm(primary) if primary else ""
    cands = [norm(c) for c in cands]
    problems = 0
    if primary:
        print("PRIMARY:", primary, "" if primary in by else "(not found in list; check spelling)")
    if len(cands) > 10:
        print(f"PROBLEM: {len(cands)} categories listed; the guideline allows at most 10.")
        problems += 1
    for i, c in enumerate(cands, 1):
        print(f"\n{i}. {c}")
        r = by.get(c)
        if not r:
            problems += 1
            print("   PROBLEM: not in the list. Do not type it in Other until you find the exact raw name.")
            near = [x["raw"] for x in rows if x["raw"].split(".")[-1] == c.split(".")[-1]]
            if near:
                print("   Same last level exists at:", "; ".join(near[:5]))
        else:
            print("   " + (r["description"] or "(no description captured)"))
            if r["note"]:
                print("   NOTE:", r["note"])
            if dnu(r):
                problems += 1
                print("   PROBLEM: the description marks this category DO NOT USE.")
        if primary:
            if c == primary:
                problems += 1
                print("   PROBLEM: this is the primary category.")
            elif primary.startswith(c + "."):
                problems += 1
                print("   PROBLEM: this is an ancestor of the primary category (adds nothing).")
            elif c.startswith(primary + "."):
                print("   ok: child of the primary category (allowed).")
        for d in cands:
            if d != c and d.startswith(c + "."):
                problems += 1
                print(f"   PROBLEM: parent of another listed category ({d}). Keep only the more specific one.")
    print(f"\n-- {problems} problem(s) found")


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return
    rows = load()
    cmd, args = argv[0], argv[1:]
    names = "--names" in args
    args = [a for a in args if a != "--names"]
    if cmd == "search":
        search(rows, args, names)
    elif cmd == "show":
        kids = "--children" in args or "--depth" in args
        depth = None
        if "--depth" in args:
            i = args.index("--depth")
            depth = int(args[i + 1])
            args = args[:i] + args[i + 2:]
        args = [a for a in args if a != "--children"]
        show(rows, " ".join(args), kids, depth, names)
    elif cmd == "check":
        primary = None
        if "--primary" in args:
            i = args.index("--primary")
            primary = args[i + 1]
            args = args[:i] + args[i + 2:]
        check(rows, primary, args)
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
