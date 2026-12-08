#!/usr/bin/env python3
"""
Look up the facts an Entity Linking rater needs for each mention/QID pair.

    python3 qid_check.py "sildenafil=Q191521" "cvs=Q2078880" "Serengeti=NA"
    python3 qid_check.py --lang de "Griechenland=NA" "Spanien=NA"
    python3 qid_check.py --task TELUS-TASKS/task.md          # pulls the rows from task.md
    python3 qid_check.py --search "Fabrizio Moro"            # candidates only

For each pair it reports:
  * the provided item: label, description, aliases (en + --lang), instance-of (P31),
    the English Wikipedia article it is linked to, and whether it was merged (redirect)
    or does not exist;
  * TRAP flags: given name / family name item, disambiguation page, Wikimedia
    category/list/template, a broad class rather than a specific instance, a clinical
    trial or scholarly article that shares the drug's name, etc.;
  * whether the mention text equals the label or one of the aliases (case/punctuation
    folded) — aliases are accepted answers;
  * candidates: Wikidata search in --lang and English, plus the QID behind the English
    Wikipedia article for the mention, so a wrong/NA QID can be replaced.

It only gathers evidence. It does NOT decide Correct/Incorrect: the passage context
decides that (see the skill's SKILL.md). Standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

UA = "entity-linking-check/1.1 (personal research script; python-urllib)"
TIMEOUT = 25
WD_API = "https://www.wikidata.org/w/api.php"

# P31 values that are traps for this task (instance-of → warning text)
TRAP_CLASSES = {
    "Q202444": "GIVEN NAME item (only valid when the passage talks about the name itself)",
    "Q11879590": "FEMALE GIVEN NAME item (only valid when the passage talks about the name itself)",
    "Q12308941": "MALE GIVEN NAME item (only valid when the passage talks about the name itself)",
    "Q3409032": "UNISEX GIVEN NAME item (only valid when the passage talks about the name itself)",
    "Q101352": "FAMILY NAME item (only valid when the passage talks about the name itself)",
    "Q4167410": "DISAMBIGUATION PAGE (never a valid link)",
    "Q4167836": "WIKIMEDIA CATEGORY (never a valid link)",
    "Q13406463": "WIKIMEDIA LIST ARTICLE (valid only if the mention is that list)",
    "Q11266439": "WIKIMEDIA TEMPLATE (never a valid link)",
    "Q30612": "CLINICAL TRIAL (not the drug/condition itself)",
    "Q13442814": "SCHOLARLY ARTICLE (not the thing it is about)",
    "Q4504495": "WIKIMEDIA SET INDEX ARTICLE (near-disambiguation)",
    "Q22808320": "WIKIMEDIA HUMAN NAME DISAMBIGUATION PAGE (never a valid link)",
}
TRAP_DESC = re.compile(
    r"(wikimedia disambiguation|given name|family name|surname|wikimedia category|"
    r"wikimedia list|clinical trial|scholarly article|wikimedia template)", re.I)


_last_call = [0.0]


def get_json(url: str, params: dict) -> dict:
    """GET JSON with pacing and polite backoff (Wikimedia answers 429 when hurried)."""
    q = url + "?" + urllib.parse.urlencode(params)
    delay = 2.0
    for attempt in range(6):
        gap = time.time() - _last_call[0]
        if gap < 0.6:
            time.sleep(0.6 - gap)
        _last_call[0] = time.time()
        try:
            req = urllib.request.Request(q, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and attempt < 5:
                ra = e.headers.get("Retry-After")
                wait = float(ra) if ra and ra.isdigit() else delay
                time.sleep(min(wait, 30))
                delay *= 2
                continue
            return {"_error": str(e)}
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
            if attempt >= 2:
                return {"_error": str(e)}
            time.sleep(delay)
            delay *= 2
    return {"_error": "gave up after retries"}


def fold(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.casefold()
    return re.sub(r"[\W_]+", "", s)


def langs_for(lang: str) -> list[str]:
    base = lang.split("_")[0].split("-")[0].lower() if lang else "en"
    return ["en"] if base == "en" else ["en", base]


def get_entities(qids: list[str], lang: str) -> dict:
    out: dict = {}
    langs = "|".join(langs_for(lang))
    for i in range(0, len(qids), 40):
        chunk = qids[i:i + 40]
        d = get_json(WD_API, {
            "action": "wbgetentities", "ids": "|".join(chunk), "format": "json",
            "props": "labels|descriptions|aliases|claims|sitelinks",
            "languages": langs, "sitefilter": "enwiki|" + "|".join(
                f"{l}wiki" for l in langs_for(lang) if l != "en"),
        })
        if "_error" in d:
            for q in chunk:
                out[q] = {"_error": d["_error"]}
            continue
        redirects = {}
        for src, ent in d.get("entities", {}).items():
            out[src] = ent
            if ent.get("id") and ent["id"] != src:
                redirects[src] = ent["id"]
        for src, tgt in redirects.items():
            out[src]["_redirected_to"] = tgt
    return out


def labels_for(qids: list[str]) -> dict[str, str]:
    if not qids:
        return {}
    res = {}
    for i in range(0, len(qids), 45):
        d = get_json(WD_API, {"action": "wbgetentities", "ids": "|".join(qids[i:i + 45]),
                              "props": "labels", "languages": "en", "format": "json"})
        for k, v in d.get("entities", {}).items():
            res[k] = v.get("labels", {}).get("en", {}).get("value", "(no English label)")
    return res


def claim_ids(ent: dict, prop: str) -> list[str]:
    ids = []
    for c in ent.get("claims", {}).get(prop, []):
        v = c.get("mainsnak", {}).get("datavalue", {}).get("value")
        if isinstance(v, dict) and v.get("id"):
            ids.append(v["id"])
    return ids


def search_wd(text: str, lang: str, limit: int = 7) -> list[dict]:
    d = get_json(WD_API, {"action": "wbsearchentities", "search": text, "language": lang,
                          "uselang": "en", "limit": limit, "format": "json", "type": "item"})
    if "_error" in d:
        return [{"id": "?", "label": f"(search failed: {d['_error']})", "description": "retry"}]
    return d.get("search", [])


def wiki_qid(title: str, wiki: str = "en") -> tuple[str | None, str | None]:
    d = get_json(f"https://{wiki}.wikipedia.org/w/api.php", {
        "action": "query", "prop": "pageprops", "ppprop": "wikibase_item|disambiguation",
        "redirects": 1, "titles": title, "format": "json"})
    for p in d.get("query", {}).get("pages", {}).values():
        if "missing" in p:
            return None, None
        pp = p.get("pageprops", {})
        t = p.get("title")
        if "disambiguation" in pp:
            t = f"{t} [DISAMBIGUATION PAGE]"
        return pp.get("wikibase_item"), t
    return None, None


def wiki_search(text: str, wiki: str = "en", limit: int = 3) -> list[tuple[str, str | None]]:
    d = get_json(f"https://{wiki}.wikipedia.org/w/api.php", {
        "action": "query", "list": "search", "srsearch": text, "srlimit": limit, "format": "json"})
    hits = [h["title"] for h in d.get("query", {}).get("search", [])]
    out = []
    for t in hits:
        q, title = wiki_qid(t, wiki)
        out.append((title or t, q))
    return out


def parse_pair(s: str) -> tuple[str, str]:
    if "=" not in s:
        return s.strip(), "NA"
    m, q = s.rsplit("=", 1)
    q = q.strip().upper()
    if q in ("", "N/A", "NONE", "BLANK"):
        q = "NA"
    return m.strip(), q


def pairs_from_task(path: str) -> list[tuple[str, str]]:
    """Read Named Entity / QID rows from a pasted TryRating task (task.md)."""
    lines = [l.strip() for l in Path(path).read_text(encoding="utf-8").splitlines()]
    lines = [l for l in lines if l]
    pairs = []
    skip = {"named entity", "qid", "is the provided qid correct?", "yes, correct",
            "no, incorrect", "cannot be determined"}
    for i, l in enumerate(lines):
        if l.lower() == "is the provided qid correct?" and i + 1 < len(lines):
            j = i + 1
            name = lines[j] if lines[j].lower() not in skip else ""
            qid = lines[j + 1] if j + 1 < len(lines) else "NA"
            m = re.match(r"(Q\d+|NA|N/A)\b", qid, re.I)
            if name and m:
                pairs.append((name, m.group(1).upper()))
            elif name:
                pairs.append((name, "NA"))
    return pairs


def describe(qid: str, ent: dict, lang: str, p31_labels: dict[str, str]) -> list[str]:
    out = []
    if ent.get("_error"):
        return [f"  ! lookup failed: {ent['_error']}"]
    if "missing" in ent:
        return [f"  ! {qid} DOES NOT EXIST on Wikidata (deleted or invalid) -> cannot be correct"]
    if ent.get("_redirected_to"):
        out.append(f"  ! {qid} was MERGED into {ent['_redirected_to']} (redirect). "
                   f"Same entity; the live item is {ent['_redirected_to']}.")
    langs = langs_for(lang)
    for l in langs:
        lab = ent.get("labels", {}).get(l, {}).get("value")
        desc = ent.get("descriptions", {}).get(l, {}).get("value")
        als = [a["value"] for a in ent.get("aliases", {}).get(l, [])]
        long_n = sum(1 for a in als if len(a) > 60)
        als = [a for a in als if len(a) <= 60] + ([f"(+{long_n} long chemical/technical names)"] if long_n else [])
        out.append(f"  label[{l}]: {lab or '(none — check “In more languages”)'}")
        out.append(f"  description[{l}]: {desc or '(none)'}")
        if als:
            shown = als[:12]
            more = f" … +{len(als) - 12} more" if len(als) > 12 else ""
            out.append(f"  aliases[{l}]: {', '.join(shown)}{more}")
    p31 = claim_ids(ent, "P31")
    if p31:
        out.append("  instance of: " + ", ".join(f"{p31_labels.get(q, q)} ({q})" for q in p31))
    p279 = claim_ids(ent, "P279")
    if p279 and not p31:
        out.append("  subclass of: " + ", ".join(f"{p31_labels.get(q, q)} ({q})" for q in p279)
                   + "  <- a CLASS item; fine for a general named thing (drug, disease, food)"
                   " but check the mention is not a more specific instance")
    sl = ent.get("sitelinks", {})
    for k, v in sl.items():
        out.append(f"  {k} article: {v.get('title')}")
    if not sl:
        out.append("  wiki articles: none linked")
    flags = [TRAP_CLASSES[q] for q in p31 if q in TRAP_CLASSES]
    desc_en = ent.get("descriptions", {}).get("en", {}).get("value", "")
    if not flags and TRAP_DESC.search(desc_en):
        flags.append(f"description looks like a trap item: “{desc_en}”")
    for f in flags:
        out.append(f"  !! TRAP: {f}")
    return out


def name_match(mention: str, ent: dict) -> str:
    fm = fold(mention)
    if not fm:
        return "n/a"
    names = []
    for l, v in ent.get("labels", {}).items():
        names.append(("label", v["value"]))
    for l, vs in ent.get("aliases", {}).items():
        names += [("alias", a["value"]) for a in vs]
    for kind, n in names:
        if fold(n) == fm:
            return f"YES — mention equals the {kind} “{n}”"
    for kind, n in names:
        fn = fold(n)
        if fn and (fm in fn or fn in fm):
            return f"PARTIAL — mention overlaps the {kind} “{n}” (check adjective/qualifier rules)"
    return "NO — mention is not the label or an alias (may still be right: translation, abbreviation, context)"


def run(pairs: list[tuple[str, str]], lang: str, candidates: bool) -> None:
    qids = sorted({q for _, q in pairs if re.fullmatch(r"Q\d+", q)})
    ents = get_entities(qids, lang) if qids else {}
    p31_ids = sorted({p for e in ents.values() for p in claim_ids(e, "P31") + claim_ids(e, "P279")})
    p31_labels = labels_for(p31_ids)
    seen: dict[tuple[str, str], int] = {}
    for n, (mention, qid) in enumerate(pairs, 1):
        key = (mention.casefold(), qid)
        if key in seen:
            print(f"\n[{n}] {mention} = {qid}  (same as row {seen[key]}; same answer unless the "
                  f"passage uses this occurrence differently)")
            continue
        seen[key] = n
        print(f"\n[{n}] mention: “{mention}”   provided QID: {qid}")
        if qid == "Q0":
            print("  provided Q0 = model says no valid item. Check candidates below.")
        elif qid == "NA":
            print("  provided NA = model found no QID. Correct only if no valid item exists.")
        elif not re.fullmatch(r"Q\d+", qid):
            print(f"  ! “{qid}” is not a valid QID format")
        else:
            ent = ents.get(qid, {})
            for line in describe(qid, ent, lang, p31_labels):
                print(line)
            if "missing" not in ent and not ent.get("_error"):
                print(f"  name match: {name_match(mention, ent)}")
        if candidates:
            print("  candidates:")
            seen_c = set()
            for l in dict.fromkeys(langs_for(lang)[::-1]):
                for r in search_wd(mention, l):
                    if r["id"] in seen_c:
                        continue
                    seen_c.add(r["id"])
                    mark = "  <== provided" if r["id"] == qid else ""
                    print(f"    wd[{l}] {r['id']}: {r.get('label')} — {r.get('description', '(no description)')}{mark}")
            wq, wt = wiki_qid(mention, "en")
            if wq:
                mark = "  <== provided" if wq == qid else ""
                print(f"    enwiki exact title “{wt}” -> {wq}{mark}")
            base = langs_for(lang)[-1]
            if base != "en":
                lq, lt = wiki_qid(mention, base)
                if lq:
                    mark = "  <== provided" if lq == qid else ""
                    print(f"    {base}wiki exact title “{lt}” -> {lq}{mark}")
            for t, q in wiki_search(mention, "en"):
                mark = "  <== provided" if q == qid else ""
                print(f"    enwiki search “{t}” -> {q}{mark}")
    print("\nEvidence only. Decide each row from the passage context and the guideline rules.")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pairs", nargs="*", help='"mention=QID" (QID may be NA)')
    ap.add_argument("--task", help="read rows from a pasted task file (e.g. TELUS-TASKS/task.md)")
    ap.add_argument("--lang", default="en", help="task locale or language, e.g. de_DE, ja, ko_KR")
    ap.add_argument("--search", help="only search candidates for this text")
    ap.add_argument("--no-candidates", action="store_true", help="skip candidate search")
    a = ap.parse_args()
    if a.search:
        run([(a.search, "NA")], a.lang, True)
        return
    pairs = [parse_pair(p) for p in a.pairs]
    if a.task:
        pairs += pairs_from_task(a.task)
    if not pairs:
        ap.error("give mention=QID pairs, --task, or --search")
    run(pairs, a.lang, not a.no_candidates)


if __name__ == "__main__":
    main()
