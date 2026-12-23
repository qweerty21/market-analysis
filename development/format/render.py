#!/usr/bin/env python3
"""python3 render.py report.json out.html  ->  one standalone HTML file"""
import json, os, sys
sys.dont_write_bytecode = True
from report_core import *

class Page(Report):
    def fig(self, c, loc, lead=False):
        """a chart as a figure: title, subtitle, drawing, numbers table, source line"""
        got = self.spec(c, loc)
        if not got: return '<div class="fig"><p>Chart could not be built.</p></div>'
        s, tab = got; n = len(self.specs); s["alt"] = self.plain(c.get("alt") or c.get("title", ""), loc); self.specs.append(s)
        H = "h3"
        o = f'<figure class="fig" id="fig-{n}"><{H} class="ft">{self.rich(c.get("title", ""), loc + ".title", "title")}</{H}>'
        if c.get("sub"): o += f'<p class="fs">{self.rich(c["sub"], loc + ".sub")}</p>'
        o += f'<div class="plot" data-c="{n}"></div>'
        ev = s.get("events")
        if ev: o += '<ol class="evk">' + "".join(f'<li><b>{esc(e["d"])}</b> {esc(e["n"])}</li>' for e in ev) + "</ol>"
        o += "<figcaption>"
        if c.get("note"): o += f'<p class="fn">{self.rich(c["note"], loc + ".note")}</p>'
        src = "; ".join(f'<a href="#src-{self.srcnum[x]}">{esc(self.sources[x].get("short") or self.sources[x].get("publisher", x))}</a>' for x in s["srcs"])
        every = list(dict.fromkeys(src.split("; "))) if src else []
        src = "; ".join(every if len(every) <= 4 else every[:3]) + (f" and {len(every) - 3} more, listed with the numbers" if len(every) > 4 else "")
        bits = ([f"Source: {src}"] if src else []) + (["our calculation"] if s["calcd"] else []) + (["includes estimates"] if s["estd"] else [])
        line = ", ".join(bits); line = line[:1].upper() + line[1:]
        o += f'<div class="fsrc"><span>{line}.</span>'
        body = "".join("<tr>" + "".join(f'<{"th" if i == 0 or j == 0 else "td"}{" scope=col" if i == 0 else " scope=row" if j == 0 else ""}>{esc(x or "")}</{"th" if i == 0 or j == 0 else "td"}>' for j, x in enumerate(r)) + "</tr>" for i, r in enumerate(tab))
        o += f'<details class="nums"><summary>Show the numbers</summary>{"<p>Sources: " + "; ".join(every) + ".</p>" if len(every) > 4 else ""}<div class="tw"><table>{body}</table></div></details></div></figcaption></figure>'
        return o

    def cell(self, v, loc):
        """a table cell: fact reference, 'text: ...' or null"""
        if v is None: return "–"
        if isinstance(v, str) and v.startswith("text:"): return self.rich(v[5:].strip(), loc)
        p = self.pt(v, loc)
        return f'<span class="num" tabindex="0" role="button" data-t="{self.tip(p)}">{esc(p.text)}</span>' if p else '<span class="missing">?</span>'

    def spark(self, ref, loc):
        g = self.series(ref, loc)
        if not g: return ""
        v = [x for x in g[0]["val"].values() if x is not None]; a, b = min(v), max(v); n = max(len(v) - 1, 1)
        P = " ".join(f"{i/n*100:.1f},{26-(x-a)/((b-a) or 1)*22:.1f}" for i, x in enumerate(v))
        return f'<svg class="spark" viewBox="0 0 100 30" preserveAspectRatio="none" aria-hidden="true"><polyline points="{P}" vector-effect="non-scaling-stroke"/></svg>'

    def stats(self, items, loc):
        n = len(items or []); o = f'<dl class="stats" style="--c:{n if n <= 6 else -(-n // 2)}">'
        for i, x in enumerate(items or []):
            l = f"{loc}[{i}]"; self.keys(x, {"label", "ref", "sub", "spark", "sign"}, l); p = self.pt(x.get("ref"), l, bool(x.get("sign")))
            o += f'<div><dt>{self.rich(x.get("label", ""), l + ".label", "label")}</dt><dd class="n">' + (f'<span class="num" tabindex="0" role="button" data-t="{self.tip(p)}">{esc(p.text)}</span>' if p else "?") + "</dd>"
            if x.get("spark"): o += self.spark(x["spark"], l)
            if x.get("sub"): o += f'<dd class="s">{self.rich(x["sub"], l + ".sub")}</dd>'
            o += "</div>"
        return o + "</dl>"

    def head(self, b, loc):
        o = f'<h3 class="bh">{self.rich(b["title"], loc + ".title", "title")}</h3>' if b.get("title") else ""
        return o + (f'<p class="fs">{self.rich(b["sub"], loc + ".sub")}</p>' if b.get("sub") else "")

    def block(self, b, loc):
        try: return self._block(b, loc)
        except (AttributeError, TypeError, KeyError, ValueError, IndexError) as e:
            self.err(loc, f"this block is malformed ({type(e).__name__}: {e}); compare it with example.json"); return ""

    def brief(self):
        """the short version: every question on the page, opening to its short answer and a link"""
        qs = getattr(self, "qlist", [])
        if len(qs) < 4: return ""
        bare = lambda h: re.sub(r"<[^>]+>", "", re.sub(r"<sup.*?</sup>", "", h))
        li = "".join(f'<details><summary>{bare(q)}</summary><p>{a}</p><a href="#q{i}">Read the full answer</a></details>' for i, (q, a) in enumerate(qs, 1))
        return f'<section id="short" class="brief"><div class="sh"><h2>The questions this page answers</h2><p>Tap one for the short answer.</p></div><div class="bq">{li}</div></section>'

    def _block(self, b, loc):
        t = b.get("type")
        if t not in BLOCK_KEYS:
            self.err(loc, f'unknown block type "{t}". Use one of: {", ".join(BLOCK_KEYS)}'); return ""
        self.block_types.append(t); self.keys(b, BLOCK_KEYS[t] | {"type"}, loc)
        R = lambda x, k, l, kind="text": self.rich(x.get(k), f"{l}.{k}", kind) if x.get(k) else ""
        if t == "prose": return f'<div class="prose">{self.paras(b.get("text"), loc + ".text")}</div>'
        if t == "note": return f'<div class="note">{self.paras(b.get("text"), loc + ".text")}</div>'
        if t == "stats": return self.head(b, loc) + self.stats(b.get("items"), loc + ".items")
        if t == "charts": return '<div class="figs">' + "".join(self.fig(c, f"{loc}.items[{i}]") for i, c in enumerate(b.get("items") or [])) + "</div>"
        if t in ("chart", "bridge"):
            c = b.get("chart") or {} if t == "chart" else {k: v for k, v in b.items() if k not in ("text", "flip")}
            f = self.fig(c, loc if t == "bridge" else loc + ".chart")
            if not b.get("text"): return f
            return f'<div class="side{" flip" if b.get("flip") else ""}"><div class="prose">{self.paras(b["text"], loc + ".text")}</div>{f}</div>'
        if t == "question":
            if b.get("sure") not in LEVELS: self.err(loc, f'sure must be one of {", ".join(LEVELS)}')
            if not b.get("short"): self.err(loc, "question needs a short answer")
            cs = [b["chart"]] if b.get("chart") else b.get("charts") or []
            fs = "".join(self.fig(c, f"{loc}.chart{f'[{i}]' if len(cs) > 1 else ''}") for i, c in enumerate(cs))
            sure = f'<p class="sure {esc(b.get("sure"))}"><i></i>{LEVELS.get(b.get("sure"), "")}</p>'
            qh, sh = self.rich(b.get("q", ""), loc + ".q", "title"), self.rich(b.get("short", ""), loc + ".short")
            if not hasattr(self, "qlist"): self.qlist = []
            self.qlist.append((qh, sh)); qid = f"q{len(self.qlist)}"
            txt = f'<h3 class="q" id="{qid}">{qh}</h3><p class="qs">{sh}</p><div class="prose">{self.paras(b.get("text"), loc + ".text")}</div>{sure}'
            return f'<article class="ques{" side" if fs else ""}"><div>{txt}</div>{f"<div>{fs}</div>" if fs else ""}</article>'
        if t in ("scenario", "compare", "table"):
            return self.tables(b, t, loc)
        o = self.head(b, loc)
        if t == "timeline":
            o += '<ol class="time">'
            for i, x in enumerate(b.get("items") or []):
                l = f"{loc}.items[{i}]"; self.keys(x, {"date", "title", "text", "big"}, l)
                o += f'<li{" class=big" if x.get("big") else ""}><time>{esc(key_info(x.get("date", ""))[1])}</time><div><b>{R(x, "title", l)}</b><p>{R(x, "text", l)}</p></div></li>'
            return o + "</ol>"
        if t == "ownership":
            o += self.paras(b.get("text"), loc + ".text") + '<ol class="chain">'
            for i, x in enumerate(b.get("chain") or []):
                l = f"{loc}.chain[{i}]"; self.keys(x, {"name", "role", "stake", "text"}, l)
                o += f'<li><span class="mut">{R(x, "role", l, "label")}</span><b>{R(x, "name", l, "label")}</b>' + (f'<span class="big">{self.cell(x["stake"], l)}</span>' if x.get("stake") else "") + f'<p>{R(x, "text", l)}</p></li>'
            return o + "</ol>"
        if t == "people":
            o += self.paras(b.get("text"), loc + ".text")
            for i, g in enumerate(b.get("groups") or []):
                l = f"{loc}.groups[{i}]"; self.keys(g, {"title", "note", "people"}, l)
                o += f'<div class="ppl"><div><h4>{R(g, "title", l, "label")}</h4><p class="mut">{R(g, "note", l)}</p></div><ul>'
                for j, p in enumerate(g.get("people") or []):
                    m = f"{l}.people[{j}]"; self.keys(p, {"name", "role", "since", "text"}, m)
                    o += f'<li><b>{R(p, "name", m, "label")}</b><span>{R(p, "role", m, "label")}' + (f' <span class="mut">since {esc(p["since"])}</span>' if p.get("since") else "") + f'</span><p>{R(p, "text", m)}</p></li>'
                o += "</ul></div>"
            return o
        if t == "risks":
            hd = b.get("heads") or ["How it would reach the price", "How big it could be", "What would show it first"]
            o += f'<div class="risks"><div class="rh" aria-hidden="true"><span></span><span>{esc(hd[0])}</span><span>{esc(hd[1])}</span><span>{esc(hd[2])}</span></div>'
            for i, x in enumerate(b.get("items") or []):
                l = f"{loc}.items[{i}]"; self.keys(x, {"title", "path", "size", "trigger", "date", "odds", "impact"}, l)
                for k in ("title", "path", "size", "trigger", "odds", "impact"):
                    if not x.get(k): self.err(l, f'risk needs "{k}"')
                for k in ("odds", "impact"):
                    if x.get(k) and x[k] not in ("low", "medium", "high"): self.err(l, f"{k} must be low, medium or high")
                if x.get("size") and "{{" not in x["size"]: self.warn(l, "size has no {{number}}; give a sensitivity, or say why it cannot be sized")
                n = {"low": 1, "medium": 2, "high": 3}; m = lambda k: f'<span class="mtr"><span>{k.capitalize()}</span>{"".join(f"<i{chr(32)+"class=on" if j < n.get(x.get(k), 0) else ""}></i>" for j in range(3))}<span>{esc(x.get(k, ""))}</span></span>'
                dt = f'<time>{esc(key_info(x["date"])[1])}</time>' if x.get("date") else ""
                o += f'<article><header><h4>{R(x, "title", l)}</h4><p>{m("odds")}{m("impact")}</p></header><p>{R(x, "path", l)}</p><p>{R(x, "size", l)}</p><p>{dt}{R(x, "trigger", l)}</p></article>'
            return o + "</div>"
        if t == "watch":
            o += '<ol class="watch">'
            for i, x in enumerate(b.get("items") or []):
                l = f"{loc}.items[{i}]"; self.keys(x, {"date", "when", "title", "text"}, l)
                if not x.get("date") and not x.get("when"): self.err(l, 'needs a date, or "when" in words if no date is fixed')
                o += f'<li><time>{esc(key_info(x["date"])[1] if x.get("date") else x.get("when", ""))}</time><div><b>{R(x, "title", l)}</b><p>{R(x, "text", l)}</p></div></li>'
            return o + "</ol>"
        if t == "glossary":
            return f'<details class="gloss" open><summary>{R(b, "title", loc, "label") or "Terms used here"}</summary><dl>' + "".join(f'<div><dt>{self.rich(x.get("term"), f"{loc}.items[{i}].term", "label")}</dt><dd>{self.rich(x.get("text"), f"{loc}.items[{i}].text")}</dd></div>' for i, x in enumerate(b.get("items") or [])) + "</dl></details>"
        if t == "sure":
            o += self.paras(b.get("text"), loc + ".text") + '<div class="conf">'
            for i, g in enumerate(b.get("groups") or []):
                l = f"{loc}.groups[{i}]"; self.keys(g, {"level", "items"}, l)
                if g.get("level") not in LEVELS: self.err(l, f'level must be one of {", ".join(LEVELS)}')
                o += f'<div><p class="sure {esc(g.get("level"))}"><i></i>{LEVELS.get(g.get("level"), "")}</p><ul>' + "".join(f"<li>{self.rich(x, f'{l}.items[{j}]')}</li>" for j, x in enumerate(g.get("items") or [])) + "</ul></div>"
            return o + "</div>"
        if t == "columns":
            o += '<div class="cols">'
            for i, g in enumerate(b.get("cols") or []):
                l = f"{loc}.cols[{i}]"; self.keys(g, {"title", "text", "items"}, l)
                o += f'<div><h4>{R(g, "title", l, "title")}</h4>{self.paras(g.get("text"), l + ".text")}' + ("<ul>" + "".join(f"<li>{self.rich(x, f'{l}.items[{j}]')}</li>" for j, x in enumerate(g["items"])) + "</ul>" if g.get("items") else "") + "</div>"
            return o + "</div>"
        if t == "channels":
            o += '<div class="chan">'
            for i, g in enumerate(b.get("items") or []):
                l = f"{loc}.items[{i}]"; self.keys(g, {"effect", "title", "text"}, l)
                if g.get("effect") not in EFFECTS: self.err(l, f'effect must be one of {", ".join(EFFECTS)}')
                o += f'<div class="{esc(g.get("effect"))}"><span class="eff">{EFFECTS.get(g.get("effect"), "")}</span><h4>{R(g, "title", l, "title")}</h4><p>{R(g, "text", l)}</p></div>'
            return o + "</div>"
        return o

    def tables(self, b, t, loc):
        cols = list(b.get("cols") or b.get("entities") or []); foc = b.get("base") if t == "scenario" else b.get("focus")
        fi = cols.index(foc) if foc in cols else None
        if foc and fi is None: self.err(loc, f'"{foc}" is not one of {cols}')
        o = self.head(b, loc) if t != "table" else ""
        T = f'<div class="tw"><table class="{t}"><thead><tr><th scope="col">{esc(b.get("corner") or b.get("axis") or "")}</th>' + "".join(f'<th scope="col"{" class=foc" if i == fi else ""}>{esc(key_info(self.label(c, loc))[1])}</th>' for i, c in enumerate(cols)) + "</tr></thead><tbody>"
        for i, r in enumerate(b.get("rows") or []):
            l = f"{loc}.rows[{i}]"; self.keys(r, {"label", "v", "ref", "bold", "basis", "best"}, l)
            if r.get("ref"):
                g = self.series(r["ref"], l); v = [f'{r["ref"]}[{c}]' if g and g[0]["val"].get(str(c)) is not None else None for c in cols]
            else: v = r.get("v") or []
            if v and len(v) != len(cols): self.err(l, f"has {len(v)} values for {len(cols)} columns")
            best = None
            if r.get("best"):
                ps = [self.pt(x, l) if isinstance(x, str) and not x.startswith("text:") else None for x in v]; ok = [(p.v, j) for j, p in enumerate(ps) if p]
                if ok: best = (max if r["best"] == "high" else min)(ok)[1]
            T += f'<tr{" class=b" if r.get("bold") else ""}{" class=grp" if not v else ""}><th scope="row">{self.rich(r.get("label", ""), l + ".label", "label")}' + (f'<small>{self.rich(r["basis"], l + ".basis", "label")}</small>' if r.get("basis") else "") + "</th>"
            T += "".join(f'<td class="{"foc " if j == fi else ""}{"best" if j == best else ""}{" tx" if isinstance(x, str) and x.startswith("text:") else ""}">{self.cell(x, f"{l}.v[{j}]")}</td>' for j, x in enumerate(v)) + ("" if v else f'<td colspan="{len(cols)}"></td>') + "</tr>"
        T += "</tbody></table></div>"
        if any(r.get("best") for r in b.get("rows") or []): T += '<p class="fs key">marks the strongest figure in the row</p>'
        if t == "scenario":
            if not b.get("assumptions"): self.err(loc, "scenario table needs its assumptions listed")
            else: T += '<div class="asm"><p>The table assumes:</p><ul>' + "".join(f"<li>{self.rich(x, f'{loc}.assumptions[{i}]')}</li>" for i, x in enumerate(b["assumptions"])) + "</ul></div>"
        if b.get("note"): T += f'<p class="fn">{self.rich(b["note"], loc + ".note")}</p>'
        if t == "table":
            ti, sub = self.rich(b.get("title", ""), loc + ".title", "title"), f'<p class="fs">{self.rich(b["sub"], loc + ".sub")}</p>' if b.get("sub") else ""
            return f'<details class="full"{"" if b.get("collapsed", True) else " open"}><summary>{ti}</summary>{sub}{T}</details>'
        return f'<div class="tblock">{o}{T}</div>'

    def html(self):
        m, h = self.meta, self.d.get("hero", {})
        self.keys(self.d, {"meta", "sources", "facts", "hero", "sections"}, "top level"); self.keys(h, {"kicker", "headline", "lead", "chart", "figures", "basis"}, "hero")
        self.keys(m, {"title", "instrument", "ticker", "module", "sector", "country", "currency", "as_of", "search", "allow", "lang"}, "meta")
        hero = f'<header class="hero"><div class="wrap"><div class="ht"><p class="kick">{self.rich(h.get("kicker", ""), "hero.kicker", "label")}</p><h1>{self.rich(h.get("headline", ""), "hero.headline", "title")}</h1>{self.paras(h.get("lead"), "hero.lead")}'
        hero += (f'<p class="basis">{self.rich(h["basis"], "hero.basis")}</p>' if h.get("basis") else "") + "</div>"
        hero += f'<div class="hc">{self.fig(h["chart"], "hero.chart") if h.get("chart") else ""}</div>{self.stats(h.get("figures"), "hero.figures")}</div></header>'
        nav, body = "", ""
        seen = set()
        for i, s in enumerate(self.d.get("sections") or []):
            l = f"sections[{i}]"; self.keys(s, {"id", "nav", "title", "lead", "blocks"}, l); sid = re.sub(r"[^a-z0-9-]", "", str(s.get("id", f"s{i}")).lower())
            if sid in seen: self.err(l, f'section id "{sid}" is used twice')
            seen.add(sid)
            if not s.get("nav") or not s.get("title"): self.err(l, "section needs nav (a short name) and title (the finding)")
            nav += f'<a href="#{sid}">{esc(s.get("nav", ""))}</a>'
            body += f'<section id="{sid}"><div class="sh"><h2>{self.rich(s.get("title", ""), l + ".title", "section")}</h2>{self.paras(s.get("lead"), l + ".lead")}</div>' + "".join(f'<div class="blk b-{b.get("type")}">{self.block(b, f"{l}.blocks[{j}]")}</div>' for j, b in enumerate(s.get("blocks") or [])) + "</section>"
        nav += '<a href="#sources">Sources</a>'
        # cited sources, then every number on the page
        src = "".join(f'<li id="src-{n}"><span>{n}</span><div><a href="{esc(o.get("url", "")) if str(o.get("url", "")).startswith(("https://", "http://")) else "#sources"}" rel="noopener noreferrer" target="_blank">{esc(o.get("title", k))}</a><small>{esc(o.get("publisher", ""))}, {esc(key_info(o.get("date", ""))[1])}{", primary source" if o.get("primary") else ""}</small></div></li>'
                      for k, n in sorted(self.srcnum.items(), key=lambda x: x[1]) for o in [self.sources[k]])
        rows = ""
        for k in self.facts:
            if k in self.used_f and k in self.cache:
                r = self.cache[k]; v = r["val"]; ks = list(v) if isinstance(v, Ser) else None
                val = fmt(v, r["unit"], r["dec"]) if ks is None else f'{fmt(v[ks[0]], r["unit"], r["dec"])} to {fmt(v[ks[-1]], r["unit"], r["dec"])} ({len(ks)} points)'
                rows += f'<tr><th scope="row">{esc(r["name"])}{f"<small>{esc(r["note"])}</small>" if r["note"] else ""}</th><td>{esc(val)}</td><td>{esc(r["period"])}</td><td>{esc(GRADES.get(r["grade"], "?"))}</td><td>{" ".join(f"<a href=#src-{self.srcnum[x]}>{self.srcnum[x]}</a>" for x in r["srcs"] if x in self.srcnum)}</td></tr>'
        body += f'<section id="sources"><div class="sh"><h2>Where the numbers come from</h2><p>Hover over or tap any number in the text to see its source, date and how solid it is.</p></div><ol class="src">{src}</ol><details class="full"><summary>Every number on this page</summary><div class="tw"><table class="all"><thead><tr><th scope="col">Figure</th><th scope="col">Value</th><th scope="col">Date or period</th><th scope="col">Kind</th><th scope="col">Source</th></tr></thead><tbody>{rows}</tbody></table></div></details><p class="mut end">This page reads public information as of {esc(key_info(m.get("as_of", ""))[1])}. It is not investment advice.</p></section>'
        rd = lambda f: open(os.path.join(HERE, f), encoding="utf-8").read()
        data = json.dumps({"specs": self.specs, "tips": self.tips}, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
        return f'''<!DOCTYPE html>
<html lang="{esc(m.get("lang", "en"))}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(m.get("title", "Report"))}</title><meta name="claude:search" content="{esc(self.plain(m.get("search", ""), "meta.search"))}">
<style>{rd("page.css")}</style></head><body>
{hero}<nav class="nav" aria-label="Sections"><div class="wrap">{nav}</div></nav><main class="wrap">{self.brief()}{body}</main>
<div id="tip" role="tooltip" hidden></div><div id="live" aria-live="polite" class="sr"></div>
<script type="application/json" id="data">{data}</script><script>{rd("charts.js")}</script></body></html>'''

if __name__ == "__main__":
    if len(sys.argv) != 3: sys.exit("usage: python3 render.py report.json out.html")
    try: data = json.load(open(sys.argv[1], encoding="utf-8"))
    except json.JSONDecodeError as e: sys.exit(f"report.json is not valid JSON: line {e.lineno}, column {e.colno}: {e.msg}")
    p = Page(data); out = p.html()
    open(sys.argv[2], "w", encoding="utf-8").write(out)
    print(f"wrote {sys.argv[2]} ({len(out)//1024} KB, {len(p.specs)} charts)")
    if p.errors:
        print(f"{len(p.errors)} problems; run check.py for the full list. First: {p.errors[0][0]}: {p.errors[0][1]}"); sys.exit(1)
