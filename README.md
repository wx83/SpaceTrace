# SpaceTRACE (static site)

Pure static HTML + CSS + JS. Every number comes from `data/site.json`.

## Layout
- `index.html`: hero, then Vision (with the definition of goal-oriented evaluation and key terms), Research questions, Highlights, Downstream applications, Explore.
- `tasks.html` (nav label **Data**): task tables, question counts, skill definitions, and the **Contribute data** window.
- `results.html`: scores, one block per level (staircase, memory, planning), skill groups, repeatability, a full example.
- `challenge.html`: leaderboard (Overall / per-dataset tabs, sortable, from `data/site.json`), tracks, how to enter, rules, timeline.
- `pipeline.html`, `contribute.html`, `faq.html`, `team.html`, `agreement.html`, `blog/introducing-spacetrace.html`.
- Every page starts with a page head and an **Overview** box (`.ov`) that links to its sections.
- `js/site.js`: injects the nav and footer (`#nav`, `#foot`), renders icons (`<i data-i="name"></i>`, set `IC`), opens the contribute window
  (any element with `data-contrib`; it prefills the GitHub proposal form through URL parameters, nothing is sent from the site), and draws the SVG charts.
- `css/site.css`: light/dark, mobile.
- `data/site.json`: built by `build_data.py` from the repo's result files. Skill one-liners are the English `ASKS_EN` in that script.
- `agreement.html` body is generated: edit `CONTRIBUTOR_AGREEMENT.md`, then `python3 -I render_agreement.py`.
- Items marked `[placeholder]` (red) need real content: partners, advisors, team, paper / dataset links, contacts, license.

## Rebuild the numbers
    python3 -I build_data.py

## Preview locally
`fetch()` of `data/site.json` needs an HTTP server (not file://):
    python3 -m http.server 8000      # then open http://localhost:8000/

## Hosting (how "permanent" project sites are usually done)
1. **GitHub Pages + custom domain** (what most benchmark sites do, e.g. index.openrsi.foundation is a static site on its own domain).
   - Put this folder in a repo (e.g. `spacetrace-index`), Settings → Pages → deploy from branch `main`, folder `/` (or `/docs`).
   - Add a `CNAME` file containing the domain (e.g. `index.spacetrace.org`) and a CNAME DNS record at the registrar pointing to `<user>.github.io`.
     GitHub issues the TLS certificate automatically. The site then survives independently of any lab server or HF Space.
   - Large media (videos, per-item traces) should not live in the Pages repo (1 GB soft limit); keep them in a HF dataset or S3 and link.
2. **Cloudflare Pages / Netlify**: same static folder, git-connected, free tier, also custom domain; slightly nicer redirects and analytics.
3. **HF static Space**: fine for demos, but 1 GB storage, no custom domain, and the URL carries the account name.

Recommended: GitHub Pages with a custom domain; keep the data JSON in the repo so numbers are versioned with the site.
