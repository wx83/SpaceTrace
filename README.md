# SpaceTRACE (static site)

Pure static HTML + CSS + JS. Every number comes from `data/site.json`.

## Layout
One page, `index.html`. The nav icons jump to its sections; there are no other pages.
- **Pyramid** (`#top`): title and the pyramid, four levels with four tiers inside each, filled to a model's mastery.
- **Partners** (`#partners`): scrolling logos from `assets/logos/`.
- **Data** (`#data`): scrolling wall of silent clip loops (`assets/clips/`, `data/clips.json`), counters, modality tiles, link to QA at a glance.
- **Results** (`#results`): one task's exam replayed question by question (`data/climb.json`).
- **Pipeline** (`#pipeline`): four animated stages.
- **Leaderboard** (`#leaderboard`): pyramid score per model, Overall and per dataset.
- **Cite** (`#cite`): BibTeX.
- `js/site.js` draws everything; `css/site.css` styles it.
- `data/site.json` is built by `build_data.py`; `data/climb.json`, `data/clips.json` and the clips by `build_home.py`.

## Rebuild the numbers
    python3 -I build_data.py
    python3 build_home.py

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
