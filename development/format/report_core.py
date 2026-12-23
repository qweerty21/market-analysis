"""Shared engine for render.py and check.py: facts, formulas, number formatting, blocks, chart specs.
Standard library only. Rendering and checking walk the same code, so what is checked is what is shown."""
import ast, datetime, difflib, html, json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
esc = lambda s: html.escape(str(s), quote=True)
GRADES = {"reported": "Reported by the source", "press": "From the press or a broker",
          "calculated": "Our calculation", "estimate": "Estimate"}
LEVELS = {"firm": "Well supported", "likely": "Likely, not proven", "open": "Open question"}
EFFECTS = {"helps": "▲ Helps", "hurts": "▼ Hurts", "mixed": "◆ Cuts both ways", "later": "▷ Works with a delay"}
CUR = {"USD": "$", "EUR": "€", "GBP": "£", "JPY": "¥", "CNY": "CN¥", "IDR": "Rp", "INR": "₹", "KRW": "₩", "BRL": "R$",
       "AUD": "A$", "CAD": "C$", "HKD": "HK$", "SGD": "S$", "TWD": "NT$", "NZD": "NZ$", "MXN": "MX$", "ZAR": "R", "THB": "฿",
       "PHP": "₱", "VND": "₫", "NGN": "₦", "TRY": "₺", "ILS": "₪", "CHF": "CHF ", "SEK": "SEK ", "NOK": "NOK ", "DKK": "DKK ",
       "PLN": "PLN ", "CZK": "CZK ", "HUF": "HUF ", "MYR": "RM", "SAR": "SAR ", "AED": "AED ", "EGP": "E£", "ARS": "ARS ",
       "CLP": "CLP ", "COP": "COP ", "PKR": "PKR ", "KES": "KSh ", "QAR": "QAR ", "KWD": "KWD "}
MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()

# ---------- dates and period keys ----------
def key_info(k):
    """period key -> (time as decimal year or None, long label, short label)"""
    k = str(k)
    m = re.fullmatch(r"(\d{4})-(\d\d)-(\d\d)", k)
    if m:
        d = parse_date(k)
        if d:
            return d.year + (d.timetuple().tm_yday - 1) / 365.25, f"{d.day} {MON[d.month-1]} {d.year}", f"{d.day} {MON[d.month-1]}"
    m = re.fullmatch(r"(\d{4})-(\d\d)", k)
    if m and 1 <= int(m[2]) <= 12:
        y, mo = int(m[1]), int(m[2])
        return y + (mo - .5) / 12, f"{MON[mo-1]} {y}", f"{MON[mo-1]} ’{y % 100:02d}"
    m = re.fullmatch(r"(?:FY)?(\d{4})", k)
    if m:
        return int(m[1]) + .5, k, k
    m = re.fullmatch(r"Q([1-4]) (\d{4})", k)
    if m:
        return int(m[2]) + (int(m[1]) - .5) / 4, k, f"Q{m[1]} ’{m[2][2:]}"
    m = re.fullmatch(r"(\S+) (\d{4})", k)
    return None, k, (f"{m[1]} ’{m[2][2:]}" if m else k)

def parse_date(s):
    try:
        p = [int(x) for x in str(s).split("-")]
        return datetime.date(*(p + [1, 1])[:3]) if 1 <= len(p) <= 3 else None
    except Exception:
        return None

def nice_period(s):
    s = str(s)
    return re.sub(r"\b\d{4}-\d\d(?:-\d\d)?\b", lambda m: key_info(m[0])[1], s)

# ---------- number formatting ----------
def unit_parts(u):
    """'USD bn' -> ('$','bn'); '%' -> ('','%'); 'Mt' -> ('',' Mt'); 'USD /bbl' -> ('$','/bbl')"""
    u = (u or "").strip()
    pre = ""
    w = u.split(" ", 1)
    if w[0] in CUR:
        pre, u = CUR[w[0]], (w[1] if len(w) > 1 else "")
    if u in ("", "%", "x", "tn", "bn", "m", "k") or u.startswith("/"):
        return pre, u
    m = re.match(r"(tn|bn|m|k)( ?/.*)$", u)
    if m:
        return pre, m[1] + m[2]
    if u == "pp":
        return pre, " pts"
    return pre, " " + u

def default_dec(vals, u):
    if u in ("%", "pp", "x"):
        return 1
    if u == "bp":
        return 0
    m = max([abs(v) for v in vals if v is not None] or [0])
    if all(v is None or float(v).is_integer() for v in vals):
        return 0
    return 0 if m >= 100 else 1 if m >= 10 else 2

def fmt(v, u="", d=None, sign=False, bare=False):
    if v is None:
        return "n/a"
    if d is None:
        d = default_dec([v], u)
    pre, suf = unit_parts(u)
    s = f"{abs(v):,.{d}f}"
    zero = float(s.replace(",", "")) == 0
    sg = "" if zero else "−" if v < 0 else "+" if sign else ""
    return sg + s if bare else sg + pre + s + suf

# ---------- formulas ----------
class Ser(dict):
    """ordered key -> number"""
def _bin(a, b, op):
    if isinstance(a, Ser) and isinstance(b, Ser):
        r = Ser((k, op(a[k], b[k])) for k in a if k in b and a[k] is not None and b[k] is not None)
        if not r:
            raise ValueError("the two series share no period keys")
        return r
    if isinstance(a, Ser):
        return Ser((k, None if x is None else op(x, b)) for k, x in a.items())
    if isinstance(b, Ser):
        return Ser((k, None if x is None else op(a, x)) for k, x in b.items())
    return op(a, b)
def _map(a, f):
    return Ser((k, None if x is None else f(x)) for k, x in a.items()) if isinstance(a, Ser) else f(a)
def _flat(a):
    out = []
    for x in a:
        out += [v for v in x.values() if v is not None] if isinstance(x, Ser) else [x]
    return out
def _lag(s, n, f):
    ks = list(s); n = int(n)
    r = Ser()
    for i, k in enumerate(ks):
        if i >= n and s[k] is not None and s[ks[i-n]] is not None:
            r[k] = f(s[k], s[ks[i-n]])
    return r
def _cum(s):
    t, r = 0, Ser()
    for k, v in s.items():
        t += v or 0; r[k] = t
    return r
def _roll(s, n):
    ks = list(s); n = int(n)
    return Ser((ks[i], sum(s[k] for k in ks[i-n+1:i+1]) / n) for i in range(n-1, len(ks)) if all(s[k] is not None for k in ks[i-n+1:i+1]))
def _index(s, base=100):
    if 1900 <= base <= 2100: raise ValueError("index(s, base) scales the first point to base, normally 100; it does not take a year. Start the series at that year instead")
    f = next(v for v in s.values() if v is not None)
    return _map(s, lambda x: x / f * base)
_pct = lambda a, b: _bin(a, b, lambda x, y: (x / y - 1) * 100)
FUNCS = {
    "pct": _pct, "share": lambda a, b: _bin(a, b, lambda x, y: x / y * 100),
    "yoy": lambda s, n=1: _lag(s, n, lambda a, b: (a / b - 1) * 100), "diff": lambda s, n=1: _lag(s, n, lambda a, b: a - b),
    "index": lambda s, base=100: _index(s, base),
    "cum": _cum, "roll": _roll, "sum": lambda *a: sum(_flat(a)), "avg": lambda *a: (lambda l: sum(l) / len(l))(_flat(a)),
    "min": lambda *a: min(_flat(a)), "max": lambda *a: max(_flat(a)), "abs": lambda a: _map(a, abs),
    "cagr": lambda a, b, yrs: ((b / a) ** (1 / yrs) - 1) * 100, "sqrt": lambda a: _map(a, math.sqrt),
    "exp": lambda a: _map(a, math.exp), "log": lambda a: _map(a, math.log), "round": lambda a, n=0: _map(a, lambda x: round(x, int(n)))}
OPS = {ast.Add: lambda a, b: a + b, ast.Sub: lambda a, b: a - b, ast.Mult: lambda a, b: a * b, ast.Div: lambda a, b: a / b, ast.Pow: lambda a, b: a ** b}
REF = re.compile(r"([A-Za-z_]\w*)(?:\[([^\]]+)\])?")

def parse_formula(f):
    """returns (ast, {var: (id, key)})"""
    refs = {}
    def sub(m):
        after = f[m.end():].lstrip()
        if m[1] in FUNCS and after.startswith("("):
            return m[0]
        v = f"_r{len(refs)}"
        refs[v] = (m[1], m[2])
        return v
    return ast.parse(re.sub(REF, sub, f), mode="eval").body, refs

def run_ast(n, env):
    if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
        return n.value
    if isinstance(n, ast.Name) and n.id in env:
        return env[n.id]
    if isinstance(n, ast.BinOp) and type(n.op) in OPS:
        return _bin(run_ast(n.left, env), run_ast(n.right, env), OPS[type(n.op)])
    if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)):
        v = run_ast(n.operand, env)
        return _map(v, lambda x: -x) if isinstance(n.op, ast.USub) else v
    if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in FUNCS and not n.keywords:
        return FUNCS[n.func.id](*[run_ast(a, env) for a in n.args])
    raise ValueError("only numbers, fact ids, + - * / **, brackets and the listed functions are allowed")

class Pt:
    __slots__ = ("v", "text", "bare", "unit", "dec", "fid", "key", "grade", "est")

FACT_KEYS = {"name", "v", "x", "f", "unit", "dec", "period", "src", "grade", "note", "est_from"}
BLOCK_KEYS = {
    "prose": {"text"}, "stats": {"title", "items"}, "chart": {"chart", "text", "flip"}, "charts": {"items"},
    "bridge": {"title", "sub", "start", "steps", "end", "text", "note", "alt", "tol", "flip", "full_axis"},
    "question": {"q", "short", "text", "chart", "charts", "sure"}, "scenario": {"title", "sub", "cols", "rows", "base", "note", "assumptions", "axis"},
    "compare": {"title", "sub", "entities", "rows", "focus", "note"}, "timeline": {"title", "items"},
    "ownership": {"title", "chain", "text"}, "people": {"title", "text", "groups"}, "risks": {"title", "items", "heads"},
    "watch": {"title", "items"}, "table": {"title", "sub", "cols", "rows", "note", "collapsed", "corner"}, "glossary": {"title", "items"},
    "sure": {"title", "text", "groups"}, "columns": {"title", "cols"}, "channels": {"title", "items"}, "note": {"text"}}
C0 = {"type", "title", "sub", "alt", "note", "h"}
CHART_KEYS = {
    "line": C0 | {"series", "events", "bands", "refs", "panel2", "zero"}, "area": C0 | {"series", "share", "events"},
    "column": C0 | {"series", "rows", "highlight", "under", "refs", "events"}, "grouped": C0 | {"series", "rows", "keys", "refs"},
    "stacked": C0 | {"series", "rows", "keys", "share", "total", "tol"}, "bar": C0 | {"rows", "sort", "refs", "series", "keys"},
    "bridge": C0 | {"start", "steps", "end", "tol", "full_axis"}, "dumbbell": C0 | {"rows", "a_name", "b_name"},
    "scatter": C0 | {"points", "x_name", "y_name", "zero"}, "heatmap": C0 | {"rows", "cols", "cells", "f", "unit", "dec", "base", "diverging", "mid", "low_is_good"},
    "range": C0 | {"rows", "names"}, "multiples": C0 | {"panels", "kind", "own_scale"}, "waffle": C0 | {"parts", "whole", "rest", "unit_name"},
    "split": C0 | {"parts", "whole", "rest", "tol"}}

class Report:
    def __init__(self, data):
        self.d, self.errors, self.warnings, self.texts = data, [], [], []
        self.facts, self.sources, self.meta = data.get("facts", {}), data.get("sources", {}), data.get("meta", {})
        self.cache, self.tips, self.tipidx, self.specs, self.busy = {}, [], {}, [], set()
        self.used_f, self.used_s, self.chart_types, self.block_types, self.srcnum = set(), set(), [], [], {}

    def err(self, loc, msg):
        if (loc, msg) not in self.errors: self.errors.append((loc, msg))
    def warn(self, loc, msg):
        if (loc, msg) not in self.warnings: self.warnings.append((loc, msg))
    def keys(self, o, allowed, loc):
        for k in o:
            if k not in allowed:
                g = difflib.get_close_matches(k, allowed, 1)
                self.err(loc, f'unknown field "{k}"' + (f'; did you mean "{g[0]}"?' if g else f'. Allowed: {", ".join(sorted(allowed))}'))

    # ----- facts -----
    def fact(self, fid, loc):
        """evaluated fact: dict(val=float|Ser, unit, dec, grade, srcs, period, name)"""
        if fid in self.cache: return self.cache[fid]
        f = self.facts.get(fid)
        if not isinstance(f, dict):
            g = difflib.get_close_matches(str(fid), self.facts, 1)
            self.err(loc, f'unknown fact "{fid}"' + (f'; did you mean "{g[0]}"?' if g else "; add it to facts"))
            return None
        if fid in self.busy:
            self.err(f"facts.{fid}", "formula refers to itself"); return None
        self.busy.add(fid)
        L = f"facts.{fid}"
        srcs = f.get("src", []); srcs = [srcs] if isinstance(srcs, str) else list(srcs)
        grade, unit, inputs, val = f.get("grade"), f.get("unit", ""), [], None
        periods = []
        try:
            if "f" in f:
                tree, refs = parse_formula(f["f"]); env = {}; low = "calculated"
                for var, (i, k) in refs.items():
                    r = self.fact(i, L)
                    if r is None: raise ValueError(f'it needs "{i}", which is missing or broken')
                    self.used_f.add(i)
                    v = r["val"]
                    if k is not None: k, v = self.pick(r, k)
                    env[var] = v; inputs.append((i, k if k is not None else None))
                    srcs += [s for s in r["srcs"] if s not in srcs]
                    periods.append(key_info(k)[1] if k is not None else r["period"])
                    if r["grade"] == "estimate" or (k in r["est"]): low = "estimate"
                val = run_ast(tree, env)
                if isinstance(val, Ser) and not val: raise ValueError("the result is empty")
                if grade not in (None, "calculated", "estimate"): self.err(L, f'grade "{grade}" cannot go with a formula; leave grade out, or use "estimate"')
                grade = "estimate" if "estimate" in (grade, low) else "calculated"
            elif "x" in f:
                if len(f["x"]) != len(f.get("v", [])): raise ValueError(f'x has {len(f["x"])} keys but v has {len(f.get("v", []))} values')
                if len(set(map(str, f["x"]))) != len(f["x"]): raise ValueError("x has a repeated key")
                val = Ser((str(k), None if v is None else float(v)) for k, v in zip(f["x"], f["v"]))
            else:
                if isinstance(f.get("v"), bool) or not isinstance(f.get("v"), (int, float)): raise ValueError('needs a number in "v" (or a formula in "f")')
                val = float(f["v"])
        except ZeroDivisionError:
            self.err(L, f'formula divides by zero: {f.get("f")}')
        except Exception as e:
            self.err(L, f'{"formula " + repr(f["f"]) + " does not evaluate: " if "f" in f else ""}{e}')
        self.busy.discard(fid)
        if val is None: return None
        est = set()
        if isinstance(val, Ser) and f.get("est_from") is not None:
            ks = list(val)
            if str(f["est_from"]) in ks: est = set(ks[ks.index(str(f["est_from"])):])
            else: self.err(L, f'est_from "{f["est_from"]}" is not one of the x keys')
        if isinstance(val, Ser) and "f" in f:
            for i, k in inputs:
                if k is None: est |= {q for q in self.cache[i]["est"] if q in val} if i in self.cache else set()
        period = f.get("period")
        if not period:
            if isinstance(val, Ser):
                ks = list(val); period = f"{key_info(ks[0])[1]} to {key_info(ks[-1])[1]}"
            elif periods: period = " and ".join(dict.fromkeys(p for p in periods if p))
        r = dict(val=val, unit=unit, dec=f.get("dec"), grade=grade, srcs=srcs, period=nice_period(period or ""), name=f.get("name", fid), est=est, inputs=inputs, note=f.get("note"))
        if r["dec"] is None: r["dec"] = default_dec(list(val.values()) if isinstance(val, Ser) else [val], unit)
        self.cache[fid] = r
        return r

    @staticmethod
    def pick(r, k):
        if not isinstance(r["val"], Ser): raise ValueError(f'"{r["name"]}" is a single number, so [{k}] cannot be used on it')
        s = {q: v for q, v in r["val"].items() if v is not None}; ks = list(s); k = str(k).strip().strip("\"'")
        k = {"last": ks[-1], "first": ks[0], "prev": ks[-2] if len(ks) > 1 else ks[0], "max": max(ks, key=s.get), "min": min(ks, key=s.get)}.get(k, k)
        if k not in s: raise ValueError(f'"{r["name"]}" has no value at [{k}]; its keys run {ks[0]} to {ks[-1]}')
        return k, s[k]

    def split_ref(self, ref):
        m = re.fullmatch(r"\s*([A-Za-z_]\w*)(?:\[([^\]]+)\])?\s*", ref)
        return (m[1], m[2]) if m else (None, None)

    def pt(self, ref, loc, sign=False):
        """one number for display. ref = 'id' or 'id[key]'; null = gap"""
        if ref is None: return None
        if not isinstance(ref, str):
            self.err(loc, f"bare number {ref}: put it in facts and use its id here"); return None
        i, k = self.split_ref(ref)
        if i is None:
            self.err(loc, f'"{ref}" is not a fact reference; write fact_id or fact_id[key]'); return None
        r = self.fact(i, loc)
        if r is None: return None
        self.used_f.add(i); [self.use_src(s, loc) for s in r["srcs"]]
        v = r["val"]
        if isinstance(v, Ser):
            if k is None:
                self.err(loc, f'"{i}" is a series; say which point, for example {i}[last]'); return None
            try: k, v = self.pick(r, k)
            except ValueError as e: self.err(loc, str(e)); return None
        elif k is not None:
            self.err(loc, f'"{i}" is a single number, so [{k}] cannot be used'); return None
        p = Pt(); p.v, p.unit, p.dec, p.fid, p.key = v, r["unit"], r["dec"], i, k
        p.est = k in r["est"] or r["grade"] == "estimate"; p.grade = "estimate" if p.est else r["grade"]
        p.text, p.bare = fmt(v, p.unit, p.dec, sign), fmt(v, p.unit, p.dec, sign, True)
        return p

    def series(self, ref, loc):
        i, k = self.split_ref(ref) if isinstance(ref, str) else (None, None)
        if i is None or k is not None:
            self.err(loc, f'"{ref}" must be the id of a series fact (one with x and v, or a formula over series)'); return None
        r = self.fact(i, loc)
        if r is None: return None
        if not isinstance(r["val"], Ser):
            self.err(loc, f'"{i}" is a single number; a series is needed here'); return None
        self.used_f.add(i); [self.use_src(s, loc) for s in r["srcs"]]
        return r, i

    def use_src(self, s, loc):
        if s not in self.sources:
            g = difflib.get_close_matches(str(s), self.sources, 1)
            self.err(loc, f'unknown source "{s}"' + (f'; did you mean "{g[0]}"?' if g else "; add it to sources")); return None
        self.used_s.add(s)
        return self.srcnum.setdefault(s, len(self.srcnum) + 1)

    def tip(self, p):
        """index of the tooltip for a point"""
        key = (p.fid, p.key)
        if key not in self.tipidx:
            r = self.cache[p.fid]; rows = []
            for i, k in r["inputs"][:5]:
                q = self.cache.get(i)
                if q and k is None and isinstance(q["val"], Ser): k = p.key if p.key in q["val"] else None
                if q and (k is not None or not isinstance(q["val"], Ser)):
                    rows.append([q["name"] + (f", {key_info(k)[1]}" if k else ""), fmt(q["val"][k] if k is not None else q["val"], q["unit"], q["dec"])])
            self.tipidx[key] = len(self.tips)
            self.tips.append({"v": p.text, "n": r["name"], "p": key_info(p.key)[1] if p.key else r["period"], "g": GRADES.get(p.grade, p.grade or ""), "note": r["note"] or "",
                              "from": rows, "s": [self.src_name(s) for s in r["srcs"] if s in self.sources][:4]})
        return self.tipidx[key]

    def src_name(self, s):
        o = self.sources[s]
        return f'{o.get("publisher", "")}: {o.get("title", s)}' + (f' ({key_info(o["date"])[1]})' if o.get("date") else "")

    # ----- text -----
    TOK = re.compile(r"\{\{\s*([^}|]+?)\s*(?:\|\s*([^}]*?)\s*)?\}\}")
    def tok(self, m, loc):
        ref, mod = html.unescape(m[1]), m[2] or ""
        p = self.pt(ref, loc)
        if p is None: return None, "?"
        x = re.fullmatch(r"(\+)?(abs)?(bare)?\s*(\d)?", mod)
        if not x:
            self.err(loc, f'unknown number style "|{mod}" in {{{{{ref}}}}}; use |+ |abs |bare or a digit for decimals'); return p, p.text
        d = int(x[4]) if x[4] else p.dec
        return p, fmt(abs(p.v) if x[2] else p.v, p.unit, d, bool(x[1]), bool(x[3]))
    def rich(self, text, loc, kind="text"):
        """escaped HTML with number tokens, [[source]] marks, **bold**, *italic*"""
        if text is None: return ""
        if not isinstance(text, str):
            self.err(loc, f"expected text, found {type(text).__name__}"); return ""
        self.texts.append((loc, text, kind)); hold = []
        def tk(m):
            p, s = self.tok(m, loc)
            hold.append(f'<span class="num" tabindex="0" role="button" data-t="{self.tip(p)}">{esc(s)}</span>' if p else '<span class="missing">?</span>')
            return f"\x01{len(hold)-1}\x02"
        def sr(m):
            out = []
            for s in m[1].split(","):
                n = self.use_src(html.unescape(s.strip()), loc)
                if n: out.append(f'<a class="cite" href="#src-{n}" title="{esc(self.src_name(s.strip()))}">{n}</a>')
            hold.append("<sup>" + " ".join(out) + "</sup>"); return f"\x01{len(hold)-1}\x02"
        s = re.sub(self.TOK, tk, esc(text.replace("\x01", "").replace("\x02", "")))
        if "{{" in s: self.err(loc, "a {{token}} is not closed properly")
        s = re.sub(r"\s*\[\[([^\]]+)\]\]", sr, s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s); s = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", s)
        return re.sub("\x01(\\d+)\x02", lambda m: hold[int(m[1])], s)
    def plain(self, text, loc):
        """same text with numbers filled in, no markup (for SVG labels and aria); not re-checked"""
        if not text: return ""
        s = re.sub(self.TOK, lambda m: self.tok(m, loc)[1], str(text))
        return re.sub(r"\*+", "", re.sub(r"\s*\[\[[^\]]+\]\]", "", s))
    def label(self, text, loc):
        self.texts.append((loc, str(text), "label")); return self.plain(text, loc)
    def paras(self, t, loc, cls=""):
        t = [t] if isinstance(t, str) else (t or [])
        return "".join(f'<p{cls}>{self.rich(x, f"{loc}[{i}]", "para")}</p>' for i, x in enumerate(t))

    # ----- charts -----
    def spec(self, c, loc):
        """chart JSON -> (drawing spec for charts.js, table rows for the numbers view)"""
        t = c.get("type")
        if t not in CHART_KEYS:
            self.err(loc, f'unknown chart type "{t}". Use one of: {", ".join(CHART_KEYS)}'); return None
        self.keys(c, CHART_KEYS[t], loc); self.chart_types.append(t)
        if not c.get("title"): self.err(loc, "chart needs a title")
        pts, units = [], []
        def P(ref, l, sign=False):
            p = self.pt(ref, l, sign)
            if p is None: return None
            pts.append(p); units.append(p.unit)
            return {"v": p.v, "l": p.text, "b": p.bare, "e": int(p.est)}
        def SER(o, l):
            got = self.series(o.get("ref"), l)
            if not got: return None
            r, i = got; out = {}
            for k in r["val"]:
                if r["val"][k] is not None: out[k] = P(f"{i}[{k}]", l)
            return {"name": self.label(o.get("name") or r["name"], l), "pts": out, "step": bool(o.get("step")), "muted": bool(o.get("muted")), "slot": o.get("slot"), "unit": r["unit"]}
        def one_unit(us, l):
            us = [u for u in dict.fromkeys(us)]
            if len(us) > 1: self.err(l, f'different units on one axis ({", ".join(repr(u) for u in us)}); use panel2, small multiples or an index() formula')
            a, b = unit_parts(us[0] if us else ""); return {"pre": a, "suf": b}
        def order(ss):
            ks = list(dict.fromkeys(k for s in ss for k in s["pts"])); ti = [key_info(k)[0] for k in ks]
            time = bool(ks) and all(x is not None for x in ti)
            if time: ks = sorted(ks, key=lambda k: key_info(k)[0])
            return time, [{"k": k, "l": key_info(k)[1], "s": key_info(k)[2], "t": key_info(k)[0]} for k in ks]
        def slist(lst, l):
            r = [SER(o, f"{l}[{i}]") for i, o in enumerate(lst or [])]
            r = [x for x in r if x]
            if not r: self.err(l, "needs at least one series")
            if len(r) > 6: self.err(l, "more than 6 series; fold the smallest into Other or use multiples")
            return r
        def table(ss, ks, corner=""):
            return [[corner] + [s["name"] for s in ss]] + [[k["l"]] + [s["pts"][k["k"]]["l"] if k["k"] in s["pts"] else "" for s in ss] for k in ks]
        def refs(l):
            out = []
            for i, o in enumerate(c.get("refs") or []):
                p = P(o.get("ref"), f"{l}.refs[{i}]")
                if p: out.append({**p, "n": self.label(o.get("label", ""), l)})
            return out
        def events(time, ks, l):
            out = []
            for i, o in enumerate(c.get("events") or []):
                tt = key_info(o.get("x"))[0]
                if time and tt is None: self.err(f"{l}.events[{i}]", f'x "{o.get("x")}" must be a date such as 2026-09 or 2026-09-17'); continue
                if not time and str(o.get("x")) not in [k["k"] for k in ks]: self.err(f"{l}.events[{i}]", f'x "{o.get("x")}" is not one of the chart keys'); continue
                out.append({"t": tt, "k": str(o["x"]), "d": key_info(o["x"])[1], "n": self.label(o.get("label", ""), f"{l}.events[{i}]")})
            return sorted(out, key=lambda e: e["t"] or 0) if time else out
        s, tab = {"type": t}, []
        if t in ("line", "area"):
            ss = slist(c.get("series"), f"{loc}.series"); u = one_unit([x["unit"] for x in ss], loc); time, ks = order(ss + [])
            p2 = None
            if c.get("panel2"):
                self.keys(c["panel2"], {"title", "series", "kind", "zero"}, loc + ".panel2")
                s2 = slist(c["panel2"].get("series"), loc + ".panel2.series"); u2 = one_unit([x["unit"] for x in s2], loc + ".panel2")
                time, ks = order(ss + s2)
                p2 = {"title": self.label(c["panel2"].get("title", ""), loc), "series": s2, "kind": c["panel2"].get("kind", "line"), "zero": c["panel2"].get("zero"), **u2}
            if t == "area":
                for k in ks:
                    if any(k["k"] not in x["pts"] for x in ss): self.err(loc, f'area charts need every series at every key; something is missing at {k["k"]}')
                if c.get("share") and not self.errors:
                    for k in ks:
                        tot = sum(x["pts"][k["k"]]["v"] for x in ss) or 1
                        for x in ss:
                            q = x["pts"][k["k"]]; x["pts"][k["k"]] = {**q, "v": q["v"] / tot * 100, "l": fmt(q["v"] / tot * 100, "%", 1) + ("" if q["l"].endswith("%") else f' ({q["l"]})')}
                    u = {"pre": "", "suf": "%"}
            bands = []
            for i, o in enumerate(c.get("bands") or []):
                a, b = key_info(o.get("from"))[0], key_info(o.get("to"))[0]
                if a is None or b is None: self.err(f"{loc}.bands[{i}]", "from and to must be dates")
                else: bands.append({"a": a, "b": b, "n": self.label(o.get("label", ""), loc)})
            tab = table(ss + (p2["series"] if p2 else []), ks)
            s.update(u, time=time, keys=ks, series=ss, panel2=p2, bands=bands, refs=refs(loc), events=events(time, ks, loc), share=bool(c.get("share")), zero=c.get("zero"))
        elif t in ("column", "grouped", "stacked", "bar"):
            if c.get("series"):
                ss = slist(c["series"], loc + ".series"); time, ks = order(ss)
            else:
                names = c.get("keys") or [c.get("title", "Value")]; ks, ss = [], [{"name": self.label(n, f"{loc}.keys[{i}]"), "pts": {}, "unit": ""} for i, n in enumerate(names)]
                time = False
                if not c.get("rows"): self.err(loc, "needs rows or series")
                for i, r in enumerate(c.get("rows") or []):
                    l = f"{loc}.rows[{i}]"; self.keys(r, {"label", "v", "highlight", "note"}, l)
                    vs = r.get("v"); vs = vs if isinstance(vs, list) else [vs]
                    if len(vs) != len(names): self.err(l, f"has {len(vs)} values but the chart has {len(names)} keys")
                    ki = key_info(r.get("label", "")); ks.append({"k": f"{i}", "l": self.label(r.get("label", ""), l), "s": self.plain(ki[2], l), "t": ki[0], "hl": bool(r.get("highlight")), "note": self.label(r["note"], l) if r.get("note") else ""})
                    for q, v in zip(ss, vs):
                        p = P(v, l)
                        if p: q["pts"][f"{i}"] = p
                if t == "bar" and c.get("sort"): ks.sort(key=lambda k: -(ss[0]["pts"].get(k["k"]) or {"v": 0})["v"])
                time = all(k["t"] is not None for k in ks)
            if len(ss) > 6: self.err(loc, "more than 6 series; fold the smallest into Other")
            if t == "column" and len(ss) != 1: self.err(loc, "column takes one series; use grouped or stacked")
            for k in ks:
                if str(k["k"]) in [str(h) for h in c.get("highlight") or []]: k["hl"] = True
            for h in c.get("highlight") or []:
                if str(h) not in [k["k"] for k in ks]: self.err(loc, f'highlight "{h}" is not one of the chart keys')
            un = None
            if c.get("under"):
                n0 = len(units); un = SER({"ref": c["under"].get("ref"), "name": c["under"].get("name")}, loc + ".under"); del units[n0:]
                if un:
                    for k in ks: k["u"] = un["pts"][k["k"]]["l"] if k["k"] in un["pts"] else ""
            if t == "stacked":
                tr = c.get("total"); tl = tr if isinstance(tr, list) else None
                tser = self.series(tr, loc + ".total") if isinstance(tr, str) else None
                for j, k in enumerate(ks):
                    vals = [x["pts"].get(k["k"]) for x in ss]; vals = [v for v in vals if v]; tot = sum(v["v"] for v in vals); n = len(vals)
                    if not vals: continue
                    want = self.pt(f'{self.split_ref(tr)[0]}[{k["k"]}]', loc + ".total") if tser else self.pt(tl[j], loc + ".total") if tl and j < len(tl) else None
                    un0 = [p for p in pts if p.v == vals[0]["v"]][0]
                    if want: self.sums(loc, k["l"], tot, want, n, c.get("tol"))
                    k["tot"] = want.text if want else fmt(tot, un0.unit, un0.dec)
                    if c.get("share"):
                        for x in ss:
                            q = x["pts"].get(k["k"])
                            if q: x["pts"][k["k"]] = {**q, "v": q["v"] / tot * 100, "b": fmt(q["v"] / tot * 100, "%", 0), "l": fmt(q["v"] / tot * 100, "%", 1) + ("" if q["l"].endswith("%") else f' ({q["l"]})')}
            rf = refs(loc); u = one_unit(units, loc)
            if c.get("share"): u = {"pre": "", "suf": "%"}
            tab = table(ss + ([un] if un else []), ks)
            s.update(u, keys=ks, series=ss, refs=rf, time=time, share=bool(c.get("share")), events=events(time, ks, loc), under=un["name"] if un else None)
        elif t == "bridge":
            a, b = P((c.get("start") or {}).get("ref"), loc + ".start"), P((c.get("end") or {}).get("ref"), loc + ".end"); st = []
            for i, o in enumerate(c.get("steps") or []):
                l = f"{loc}.steps[{i}]"; self.keys(o, {"label", "ref", "note"}, l); p = P(o.get("ref"), l, True)
                if p: st.append({**p, "n": self.label(o.get("label", ""), l), "note": self.label(o["note"], l) if o.get("note") else ""})
            if not st: self.err(loc, "bridge needs steps")
            if a and b: self.sums(loc, "start plus steps", a["v"] + sum(x["v"] for x in st), next(p for p in pts if p.v == b["v"] and p.text == b["l"]), len(st) + 1, c.get("tol"))
            u = one_unit(["%" if x == "pp" else x for x in units], loc)
            an, bn = self.label((c.get("start") or {}).get("label", "Start"), loc), self.label((c.get("end") or {}).get("label", "End"), loc)
            s.update(u, a=a, b=b, an=an, bn=bn, dec=max([p.dec for p in pts] or [0]), steps=st, full=bool(c.get("full_axis")))
            tab = [["", ""], [an, a and a["l"]]] + [[x["n"], x["l"]] for x in st] + [[bn, b and b["l"]]]
        elif t in ("dumbbell", "range"):
            F = ("a", "b") if t == "dumbbell" else ("lo", "hi", "mid", "now"); rows = []
            nm = {"a": c.get("a_name", "Before"), "b": c.get("b_name", "After")} if t == "dumbbell" else {"lo": "Low", "hi": "High", "mid": "Middle", "now": "Now", **(c.get("names") or {})}
            nm = {k: self.label(v, loc) for k, v in nm.items()}
            for i, r in enumerate(c.get("rows") or []):
                l = f"{loc}.rows[{i}]"; self.keys(r, {"label", *F}, l); o = {"n": self.label(r.get("label", ""), l)}
                for f in F:
                    if r.get(f) is not None: o[f] = P(r[f], l)
                    elif f in F[:2]: self.err(l, f'needs "{f}"')
                rows.append(o)
            used = [f for f in F if any(f in r for r in rows)]
            s.update(one_unit(units, loc), rows=rows, names=nm, used=used)
            tab = [[""] + [nm[f] for f in used]] + [[r["n"]] + [(r.get(f) or {}).get("l", "") for f in used] for r in rows]
        elif t == "scatter":
            ps = []; ux, uy = [], []
            for i, o in enumerate(c.get("points") or []):
                l = f"{loc}.points[{i}]"; self.keys(o, {"label", "x", "y", "highlight", "group"}, l); x, y = P(o.get("x"), l), P(o.get("y"), l)
                if x and y: ux.append(units[-2]); uy.append(units[-1]); ps.append({"n": self.label(o.get("label", ""), l), "x": x, "y": y, "hl": bool(o.get("highlight")), "g": o.get("group")})
            s.update(points=ps, ax=one_unit(ux, loc + " x"), ay=one_unit(uy, loc + " y"), xn=self.label(c.get("x_name", ""), loc), yn=self.label(c.get("y_name", ""), loc), zero=c.get("zero"))
            if not c.get("x_name") or not c.get("y_name"): self.err(loc, "scatter needs x_name and y_name")
            tab = [["", s["xn"], s["yn"]]] + [[p["n"], p["x"]["l"], p["y"]["l"]] for p in ps]
        elif t == "heatmap":
            R, K = c.get("rows") or {}, c.get("cols") or {}; cells = []
            if "f" in c:
                try:
                    tree, rf = parse_formula(c["f"]); env = {}
                    for v, (i, k) in rf.items():
                        if i in ("row", "col"): continue
                        p = self.pt(i if k is None else f"{i}[{k}]", loc + ".f")
                        if p is None: raise ValueError(f'"{i}" is missing')
                        env[v] = p.v; pts.append(p)
                    for a in R.get("values", []):
                        line = []
                        for b in K.get("values", []):
                            x = run_ast(tree, {**env, **{v: (a if i == "row" else b) for v, (i, k) in rf.items() if i in ("row", "col")}})
                            line.append({"v": x, "l": fmt(x, c.get("unit", ""), c.get("dec")), "b": fmt(x, c.get("unit", ""), c.get("dec"), False, True), "e": 1})
                        cells.append(line)
                    rl = [fmt(a, R.get("unit", ""), R.get("dec", 0 if float(a).is_integer() else None), bool(R.get("sign"))) for a in R.get("values", [])]
                    cl = [fmt(a, K.get("unit", ""), K.get("dec", 0 if float(a).is_integer() else None), bool(K.get("sign"))) for a in K.get("values", [])]
                    s["calc"] = 1
                except Exception as e: self.err(loc, f"grid formula does not evaluate: {e}"); return None
            else:
                rl, cl = [self.label(x, loc) for x in R.get("labels", [])], [self.label(x, loc) for x in K.get("labels", [])]
                for i, line in enumerate(c.get("cells") or []):
                    cells.append([P(x, f"{loc}.cells[{i}][{j}]") for j, x in enumerate(line)])
                    if len(line) != len(cl): self.err(f"{loc}.cells[{i}]", f"has {len(line)} cells for {len(cl)} columns")
                if len(cells) != len(rl): self.err(loc, f"{len(cells)} rows of cells for {len(rl)} row labels")
                if not c.get("diverging"): one_unit(units, loc)
            if not cells: self.err(loc, "heatmap has no cells"); return None
            bs = c.get("base")
            if bs is not None:
                rv, kv = R.get("values"), K.get("values")
                if rv and kv and bs[0] in rv and bs[1] in kv: bs = [rv.index(bs[0]), kv.index(bs[1])]
                elif not (0 <= bs[0] < len(cells) and 0 <= bs[1] < len(cells[0])): self.err(loc, f"base {bs} is not a cell: give the row and column values, or positions counted from 0"); bs = None
            mid = c.get("mid", 0)
            if isinstance(mid, str): q = self.pt(mid, loc); mid = q.v if q else 0
            s.update(cells=cells, rl=rl, cl=cl, rn=self.label(R.get("name", ""), loc), cn=self.label(K.get("name", ""), loc), div=bool(c.get("diverging")), mid=mid, base=bs, flip=bool(c.get("low_is_good")))
            tab = [[f'{s["rn"]} \\ {s["cn"]}' if s["rn"] or s["cn"] else ""] + cl] + [[rl[i] if i < len(rl) else ""] + [x["l"] if x else "" for x in line] for i, line in enumerate(cells)]
        elif t == "multiples":
            ps = []
            for i, o in enumerate(c.get("panels") or []):
                l = f"{loc}.panels[{i}]"; self.keys(o, {"title", "series", "ref", "highlight"}, l)
                ss = slist(o.get("series") or [{"ref": o.get("ref")}], l); time, ks = order(ss)
                ps.append({"title": self.label(o.get("title", ""), l), "series": ss, "keys": ks, "time": time, "hl": bool(o.get("highlight")), **one_unit([x["unit"] for x in ss], l)})
            if not c.get("own_scale"): one_unit(units, loc)
            s.update(panels=ps, kind=c.get("kind", "line"), own=bool(c.get("own_scale")))
            tab = [["", "", ""]] + [[p["title"] + (f' · {x["name"]}' if len(p["series"]) > 1 else ""), k["l"], x["pts"][k["k"]]["l"]] for p in ps for x in p["series"] for k in p["keys"] if k["k"] in x["pts"]]
        elif t in ("waffle", "split"):
            w = P(c.get("whole"), loc + ".whole") if c.get("whole") else None; ps = []
            for i, o in enumerate(c.get("parts") or []):
                l = f"{loc}.parts[{i}]"; self.keys(o, {"label", "ref", "slot", "muted"}, l); p = P(o.get("ref"), l)
                if p: ps.append({**p, "n": self.label(o.get("label", ""), l), "slot": o.get("slot"), "muted": bool(o.get("muted"))})
            one_unit(units, loc); tot = sum(p["v"] for p in ps); W = w["v"] if w else tot
            if t == "waffle" and not w: self.err(loc, "waffle needs whole (the fact that equals all 1,000 squares)")
            if W and tot > W * 1.005: self.err(loc, f"parts add to {tot:g}, more than the whole {W:g}")
            if W and tot < W * .995:
                if c.get("rest"): ps.append({"v": W - tot, "l": fmt(W - tot, pts[0].unit, pts[0].dec), "n": self.label(c["rest"], loc), "rest": 1})
                elif t == "waffle" or c.get("whole"): self.err(loc, f"parts add to {tot:g} but the whole is {W:g}; add the missing part or name it in rest")
            for p in ps: p["sh"] = p["v"] / W if W else 0; p["pl"] = fmt(p["sh"] * 100, "%", 1)
            s.update(parts=ps, unit_name=self.label(c.get("unit_name", ""), loc) if c.get("unit_name") else "")
            tab = [["", "", "Share"]] + [[p["n"], p["l"], p["pl"]] for p in ps]
        s["srcs"] = list(dict.fromkeys(x for p in pts for x in self.cache[p.fid]["srcs"] if x in self.sources))
        s["calcd"] = bool(s.pop("calc", 0) or any(p.grade == "calculated" for p in pts)); s["estd"] = any(p.est for p in pts) or (t == "heatmap" and "f" in c)
        if c.get("h"): s["h"] = c["h"]
        return s, tab

    def sums(self, loc, what, got, want, n, tol=None):
        t = tol if tol is not None else .5 * 10 ** -(want.dec or 0) * (n + 1) * 1.001
        if abs(got - want.v) > t:
            f = lambda x: fmt(x, want.unit, (want.dec or 0) + 1)
            self.err(loc, f'{what} comes to {f(got)} but {want.fid} is {f(want.v)} (gap {f(want.v - got)}, allowed {t:g}). Fix a figure, or add a step for the unexplained part')
