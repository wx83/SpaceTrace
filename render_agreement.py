#!/usr/bin/env python3
"""Render CONTRIBUTOR_AGREEMENT.md into agreement.html (site wrapper + minimal markdown: headings, paragraphs,
numbered / bulleted lists, pipe tables, **bold**, *italic*, `code`, `[placeholder: ...]` → red span)."""
import re, html

SRC, DST = "CONTRIBUTOR_AGREEMENT.md", "agreement.html"
ISSUE = "https://github.com/wx83/SpaceTrace/issues/new?template=task-proposal.yml"

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`\[placeholder: (.*?)\]`", r'<span class="ph">[placeholder: \1]</span>', s)
    s = re.sub(r"`(.*?)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<![\w*])\*(?!\*)(.+?)(?<!\*)\*(?![\w*])", r"<i>\1</i>", s)
    s = re.sub(r"§(\d)", r"§\1", s)
    return s

def render(md):
    out, para, lst, tbl = [], [], None, []
    def flush_p():
        if para: out.append("<p>" + inline(" ".join(para)) + "</p>"); para.clear()
    def flush_l():
        nonlocal lst
        if lst: out.append(f"</{lst}>"); lst = None
    def flush_t():
        if tbl:
            rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in tbl if not re.match(r"^\s*\|?\s*-", r)]
            h = "<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in rows[0]) + "</tr></thead><tbody>"
            h += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[1:]) + "</tbody></table>"
            out.append(h); tbl.clear()
    for ln in md.splitlines():
        if ln.startswith("|"): flush_p(); flush_l(); tbl.append(ln); continue
        flush_t()
        m = re.match(r"^(#{1,3}) (.*)", ln)
        if m:
            flush_p(); flush_l(); lv = len(m.group(1)); t = inline(m.group(2))
            aid = re.sub(r"[^a-z0-9]+", "-", re.sub(r"<.*?>", "", t).lower()).strip("-")
            out.append(f'<div class="eyebrow">{t}</div>' if lv == 1 else f'<h{lv} id="{aid}">{t}</h{lv}>'); continue  # page title is in the page head
        m = re.match(r"^(\d+)\. (.*)", ln) or re.match(r"^(-) (.*)", ln)
        if m:
            flush_p(); kind = "ol" if m.group(1) != "-" else "ul"
            if lst != kind: flush_l(); out.append(f"<{kind}>"); lst = kind
            out.append(f"<li>{inline(m.group(2))}</li>"); continue
        if ln.startswith("   ") and lst:  # continuation of a list item
            out[-1] = out[-1][:-5] + " " + inline(ln.strip()) + "</li>"; continue
        if not ln.strip(): flush_p(); flush_l(); continue
        flush_l(); para.append(ln.strip())
    flush_p(); flush_l(); flush_t()
    return "\n".join(out)

body = render(open(SRC).read())
page = open(DST).read()
head, rest = page.split('<section class="tight"><div class="wrap prose">', 1)
_, tail = rest.split("</div></section>", 1)
cta = f'<div class="cta" style="margin-top:28px"><a class="btn pri" href="{ISSUE}">Sign and propose a task <i data-i="ext"></i></a><a class="btn" href="contribute.html">Back to Contribute</a></div>'
open(DST, "w").write(head + '<section class="tight"><div class="wrap prose">' + body + cta + "</div></section>" + tail)
print("wrote", DST, len(body), "chars")
