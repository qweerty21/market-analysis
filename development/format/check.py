#!/usr/bin/env python3
"""python3 check.py report.json  ->  exit 0 if clean, 1 if anything must be fixed"""
import collections, datetime, json, re, sys
sys.dont_write_bytecode = True
from report_core import *
from render import Page

MIN_CHARTS, MIN_TYPES, MIN_QUESTIONS = 14, 6, 5
NEED = {"question": MIN_QUESTIONS, "risks": 1, "watch": 1, "sure": 1, "table": 1, "glossary": 1, "stats": 0}
MO = r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|Sept?(?:ember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)"
ALLOWED = [r"=\s?100\b(?!%)", r"\d{4}-\d\d(?:-\d\d)?", rf"\b\d{{1,2}}(?:(?:\s*[-–]\s*|\s+(?:to|and)\s+)\d{{1,2}})?\s+{MO}\b(?:\s+\d{{4}})?", rf"\b{MO}\s+\d{{1,2}}\b(?!\d)(?:,?\s+\d{{4}})?",
           r"\b(?:Q[1-4]|H[12]|[1-4]Q|[12]H|\d{1,2}M|FY)\s?(?:\d{4}|\d{2})?\b(?![%.,]\d)", r"(?<![\w.,$€£¥₹₩%−+])(?:18|19|20|21)\d\d(?:s|\s?[-–/]\s?\d{2,4})?(?![\w%]|[.,]\d)", r"[’']\d\d\b",
           r"\b\d+(?:st|nd|rd|th)\b", r"\b\d+-(?:year|month|week|day|quarter|hour|minute|point|share|nation|member|stage)s?\b", r"\b\d{1,2}[:.]\d\d\s?(?:am|pm|GMT|UTC|WIB)\b",
           r"\b(?:S&P|Nasdaq|FTSE|Nikkei|Stoxx|CSI|KOSPI|Russell|Dow|IDX|LQ|SET|TSX|ASX|CAC|DAX|Nifty|IBEX|MIB|AEX|SMI|HSCEI|BIST|TecDAX|OMX|BSE|Topix)[- ]?\d+\b",
           r"\b(?:Level|Stage|Tier|Pillar|Article|Section|Rule|IFRS|IAS|PSAK|SFAS|ASC|Basel|Form|Phase|Type|Group of|Chapter|Schedule|Boeing|Airbus|Scope)\s\d+[A-Za-z-]*\b", r"\b(?!(?:Rp|IDR|USD|EUR|GBP|JPY|CNY|INR|US|Rs|RM)\s?\d{2})[A-Za-z]+-?\d{1,3}[A-Za-z]*\b(?![.,]\d)", r"\b\d+[A-Z]+\b"]
LABELS = ("what happened", "why it happened", "why", "why it matters", "why this matters", "what it means", "what this means", "what it means next", "what next", "what's next", "next", "key takeaway",
          "key takeaways", "takeaway", "the takeaway", "bottom line", "the bottom line", "in short", "tl;dr", "so what", "driver", "drivers", "impact", "implication", "implications", "cause", "effect", "context",
          "in summary", "in conclusion", "conclusion", "key point", "the why", "outlook", "verdict", "evidence", "our view", "how sure we are", "trigger", "size", "transmission")
GENERIC = {"overview", "introduction", "executive summary", "summary", "conclusion", "conclusions", "valuation", "risks", "key risks", "financials", "financial performance", "financial analysis", "background",
           "outlook", "catalysts", "what to watch", "questions behind the numbers", "the big picture", "big picture", "business overview", "company overview", "peers", "peer comparison", "macro", "market conditions",
           "ownership", "management", "full tables", "drivers", "key metrics", "performance", "forward-looking risks", "behind the numbers", "appendix"}
STYLE = r"\b(delv\w+|underscor\w+|testament to|tapestry|pivotal|paradigm|game[- ]chang\w+|navigat\w+ the|landscape|robust|leverag(?:e|ing) (?:its|the)|it is worth noting|it's worth noting|importantly,|notably,|not just|isn't just|more than just)"

def load(path):
    dup = []
    def hook(pairs):
        d = {}
        for k, v in pairs:
            if k in d: dup.append(k)
            d[k] = v
        return d
    try: return json.load(open(path, encoding="utf-8"), object_pairs_hook=hook), dup
    except json.JSONDecodeError as e: sys.exit(f"FAIL  not valid JSON: line {e.lineno}, column {e.colno}: {e.msg}")

def check(data, dup=()):
    p = Page(data); p.html()
    E, W, m = p.err, p.warn, p.meta
    for k in dup: E("JSON", f'"{k}" appears twice in the same object; the first one is silently lost')
    for k in ("title", "instrument", "module", "country", "currency", "as_of", "search"):
        if not m.get(k): E("meta", f'needs "{k}"')
    asof = parse_date(m.get("as_of"))
    if not asof: E("meta.as_of", "must be a date like 2026-12-23")
    ns = len(re.findall(r"[.!?](?:\s|$)", m.get("search", "")))
    if m.get("search") and not 2 <= ns <= 4: E("meta.search", f"has {ns} sentences; write two to four plain ones")
    # facts and sources
    for k, s in p.sources.items():
        L = f"sources.{k}"
        p.keys(s, {"title", "publisher", "short", "url", "date", "primary", "lang", "note"}, L)
        for q in ("title", "publisher", "url", "date"):
            if not s.get(q): E(L, f'needs "{q}"')
        if not isinstance(s.get("primary"), bool): E(L, 'needs "primary": true or false')
        if s.get("url") and not re.match(r"https?://\S+$", s["url"]): E(L, "url must start with https://")
        d = parse_date(s.get("date"))
        if s.get("date") and not d: E(L, f'date "{s["date"]}" must look like 2026-09-30, 2026-09 or 2026')
        if d and asof and d > asof: E(L, f'is dated {s["date"]}, after the report date {m["as_of"]}')
        if k not in p.used_s: W(L, "is never used; delete it or cite it with [[%s]]" % k)
    for k, f in p.facts.items():
        L = f"facts.{k}"
        if not re.fullmatch(r"[a-z][a-z0-9_]*", k): E(L, "id must be lower case letters, digits and underscores, starting with a letter")
        if k in FUNCS or k in ("row", "col"): E(L, "id is the name of a formula function; rename it")
        if not isinstance(f, dict): E(L, "must be an object"); continue
        p.keys(f, FACT_KEYS, L); p.fact(k, L)
        if not f.get("name"): E(L, 'needs "name": a plain label a reader would understand')
        if "unit" not in f: E(L, 'needs "unit" (use "" for a plain count)')
        if "f" in f and "v" in f: E(L, 'has both a value and a formula; keep one')
        if "f" not in f:
            if f.get("grade") not in GRADES: E(L, f'grade must be one of {", ".join(GRADES)}')
            if f.get("grade") == "calculated": E(L, 'is graded "calculated" but has no formula; give "f", or the grade the source deserves')
            if not f.get("period") and "x" not in f: E(L, 'needs "period": the as-of date (2026-12-23) or the period it covers (9M 2026)')
            if not f.get("src") and not (f.get("grade") == "estimate" and f.get("note")): E(L, 'needs "src"' + (", or a note explaining the assumption" if f.get("grade") == "estimate" else ""))
        for s in ([f["src"]] if isinstance(f.get("src"), str) else f.get("src") or []):
            if s not in p.sources: E(L, f'unknown source "{s}"; add it to sources')
        if k not in p.used_f: W(L, "is never used; delete it or put it to work")
        try:
            v0 = (p.fact(k, L) or {}).get("val") if k in p.used_f else None
            q = p.pt(k, L) if isinstance(v0, (int, float)) else None
            if q and q.v and not re.search(r"[1-9]", q.text): W(L, f"shows as {q.text} although it is not zero; check the formula, or an id used twice in your script")
        except Exception: pass
    # words
    allow = [re.escape(a) for a in m.get("allow", [])]; words = 0; dash = 0
    for loc, t, kind in p.texts:
        bare = re.sub(r"\{\{.*?\}\}", " ", t); bare = re.sub(r"\[\[.*?\]\]", " ", bare); n = len(t.split()); words += n if kind != "label" else 0; dash += t.count("—")
        for a in allow + ALLOWED: bare = re.sub(a, " ", bare)
        x = re.search(r"\S*\d\S*(?:\s?(?:%|percent|points?|billion|million|trillion|bn|tn))?", bare)
        if x and not (kind == "label" and re.fullmatch(r"\d{1,3}", x[0])):
            E(loc, f'bare number "{x[0].strip()}" in "{t[:70]}{"…" if len(t) > 70 else ""}": make it a fact and write {{{{fact_id}}}}, or add the phrase to meta.allow if it is a name')
        for part in re.split(r"\n", t):
            q = re.match(r"\s*\**\s*([A-Za-z';’ -]{2,28}?)\s*\**\s*[:.–—-]\s*\**\s", part + " ")
            if q and q[1].strip().lower().replace("’", "'") in LABELS and (kind != "label"): E(loc, f'starts with the label "{q[1].strip()}"; write it as an ordinary sentence')
        if kind in ("title", "section") and re.sub(r"[^a-z' -]", "", t.lower()).strip() in GENERIC | set(LABELS): E(loc, f'"{t}" is a generic heading; state the finding instead')
        if kind == "section" and len(t.split()) < 4: E(loc, f'"{t}" is too short to state a finding')
        if n > 120: E(loc, f"paragraph has {n} words; split it (limit 120, aim for under 80)")
        elif n > 90: W(loc, f"paragraph has {n} words; aim for under 80")
        s = re.search(STYLE, t, re.I)
        if s: W(loc, f'"{s[0]}" reads like stock phrasing; say it plainly')
    if dash > 5: W("text", f"{dash} em dashes; use commas or full stops")
    # shape
    C, B = collections.Counter(p.chart_types), collections.Counter(p.block_types); n = len(p.chart_types)
    if n < MIN_CHARTS: E("charts", f"{n} charts; the minimum is {MIN_CHARTS}")
    if len(C) < MIN_TYPES: E("charts", f"only {len(C)} chart types; use at least {MIN_TYPES} where the data suits them")
    if not C["bridge"]: E("charts", "no bridge; at least one number must be split into its causes")
    if not C["heatmap"] and not B["scenario"]: E("sections", "needs a scenario table or a heatmap showing how sensitive the conclusion is")
    for k, v in NEED.items():
        if B[k] < v: E("sections", f"has {B[k]} {k} block(s); needs at least {v}")
    h = data.get("hero", {})
    for k in ("kicker", "headline", "lead", "chart", "figures"):
        if not h.get(k): E("hero", f'needs "{k}"')
    if h.get("figures") and not 4 <= len(h["figures"]) <= 10: E("hero.figures", f'{len(h["figures"])} figures; use 4 to 10')
    # freshness and quality of evidence
    if asof:
        ds = [parse_date(p.sources[s].get("date")) for s in p.used_s]; ds = [d for d in ds if d]
        if ds and (asof - max(ds)).days > 60: W("sources", f"the newest source is {max(ds)}, {(asof - max(ds)).days} days before the report date")
        for x in h.get("figures") or []:
            f = p.facts.get((p.split_ref(x.get("ref") or "") or ("",))[0], {}); d = parse_date(f.get("period")) if re.fullmatch(r"\d{4}-\d\d-\d\d", str(f.get("period"))) else None
            if d and (asof - d).days > 14: W("hero.figures", f'{x.get("ref")} is as of {f["period"]}; refresh it or say the date in sub')
    raw = [f for k, f in p.facts.items() if isinstance(f, dict) and "f" not in f and k in p.used_f]
    prim = lambda f: any(p.sources.get(s, {}).get("primary") for s in ([f["src"]] if isinstance(f.get("src"), str) else f.get("src") or []))
    np = [f for f in raw if not prim(f)]
    if raw and len(np) / len(raw) > .35: W("facts", f"{len(np)} of {len(raw)} sourced facts have no primary source ({len(np)/len(raw):.0%}); aim for under 35%")
    return p, words, C, B

if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit("usage: python3 check.py report.json")
    data, dup = load(sys.argv[1]); p, words, C, B = check(data, dup)
    for l, t in p.errors: print(f"FAIL  {l}: {t}")
    for l, t in p.warnings: print(f"warn  {l}: {t}")
    print(f'{len(p.chart_types)} charts ({", ".join(f"{k} {v}" for k, v in C.most_common())}); {len(p.facts)} facts, {len(p.sources)} sources, {words:,} words')
    print("PASS" if not p.errors else f"{len(p.errors)} to fix"); sys.exit(1 if p.errors else 0)
