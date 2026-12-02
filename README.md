<div align="center">

# ⚔️ HOUSE CODE RESOL

### Engineering Portfolio · Abhilash Chary Vadla

*Winter is coming. So is my next deploy.*

[![Live Portfolio](https://img.shields.io/badge/LIVE_PORTFOLIO-C9A227?style=for-the-badge&logo=googlechrome&logoColor=161016)](https://abhilashchary.github.io/portfolio/)
[![GitHub Profile](https://img.shields.io/badge/GITHUB-24232B?style=for-the-badge&logo=github)](https://github.com/Abhilashchary)

[![Validation](https://github.com/Abhilashchary/portfolio/actions/workflows/validate.yml/badge.svg)](https://github.com/Abhilashchary/portfolio/actions/workflows/validate.yml)
[![Weekly data refresh](https://github.com/Abhilashchary/portfolio/actions/workflows/sync-stats.yml/badge.svg)](https://github.com/Abhilashchary/portfolio/actions/workflows/sync-stats.yml)

**9 flagship projects · 8 embedded applications · 47 repositories (inventory snapshot)**

</div>

## 🏰 About the realm

A Game of Thrones-inspired engineering portfolio showcasing full-stack systems, AI-assisted tools, compiler engineering and applied security. Built as a static website with HTML, CSS and vanilla JavaScript, deployed through GitHub Pages.

## 👑 Legendary conquests

| Project | Visibility | Live application | Source |
| --- | --- | --- | --- |
| CMRTC CSE-E | Private | [Launch](https://cmrtc-csee.vercel.app/) | Private |
| Virat ERP | Private | [Launch](https://virat-erp.vercel.app/) | Private |
| Resol Gate | Public | [Launch](https://resolgate.vercel.app/) | [Code](https://github.com/Abhilashchary/code-resol-vault) |
| Karmik Pro | Private | [Launch](https://karmik-pro.vercel.app/dashboard) | Private |
| Virat Billing Software | Private | Illustration | Private |
| CryptoLang | Public | [Launch](https://cryptolang.vercel.app/) | [Code](https://github.com/Abhilashchary/CryptoLang) |
| Resol Typer | Public | [Launch](https://abhilashchary.github.io/resol-typer/) | [Code](https://github.com/Abhilashchary/resol-typer) |
| HyperWeb AI | Public | [Launch](https://hyperwebai.vercel.app/) | [Code](https://github.com/Abhilashchary/hyperweb-ai-studio) |
| Secure Image Steganography | Private | [Launch](https://sis-arun.vercel.app/) | Private |

The expandable engineering archive covers 32 additional public and six additional private repositories from the recorded inventory. Public projects have source links; known deployments have launch links. The public repository carousel retrieves current GitHub metadata separately.

## 🎨 Experience and performance

- Royal gold and obsidian dark theme, warm parchment light theme, and automatic device-theme selection with locally saved preferences.
- Custom golden Hand of the King-inspired desktop cursor.
- Compact embedded application previews, expandable engineering details and external launch links.
- Viewport-based iframe loading and release of untouched offscreen applications after 45 seconds. Returning to an unloaded application reloads it; cross-origin interaction detection is best-effort.
- Repository carousel and decorative animations suspend unnecessary background activity.
- Responsive layout, coding statistics, experience timeline, achievements and on-demand résumé viewer.

External applications control their own appearance, availability and session behavior.

## 🛠 Architecture

| Path | Responsibility |
| --- | --- |
| `index.html` | Static page and generated flagship markup |
| `css/site.css` | Responsive styling, themes and cursor |
| `js/main.js` | Filters, theme, résumé, statistics and embed lifecycle |
| `js/repositories.js` | Public repository carousel and cache fallback |
| `data/projects.json` | Flagship card configuration |
| `data/repositories.json` | Public repository cache, when generated |
| `stats.json` | Coding statistics and source timestamps |
| `assets/` | Branding, imagery, cursor and résumé |
| `scripts/` | Generation, validation and synchronization |
| `tests/` | Desktop, mobile and theme smoke tests |
| `.github/workflows/` | Validation and weekly data refresh |
| `robots.txt`, `sitemap.xml` | Search engine discovery |

## ⚙️ Development

```bash
python3 -m http.server 8000
```

Open http://localhost:8000. To change flagship cards, edit `data/projects.json` and regenerate the static markup:

```bash
python3 scripts/build_projects.py
python3 scripts/build_projects.py --check
python3 scripts/validate.py
node --check js/main.js
node --check js/repositories.js
```

Browser smoke tests run through the validation workflow.

## 📊 The Maester's Ledger — automation

**Weekly schedule: Sunday at 09:00 IST (03:30 UTC).** Manual workflow dispatch remains available; changes to synchronization scripts or workflow configuration can also trigger a run.

| Data | Refresh method |
| --- | --- |
| GitHub public statistics and repository cache | Weekly authenticated API refresh |
| LeetCode and Codeforces | Weekly API refresh, with retained values on failure |
| CodeChef and Smart Interviews | Manual |
| Private repository count | Manual inventory snapshot |

The scoped GitHub Actions token is used server-side. No private source or credentials belong in public data. Workflow badges report execution status, not guaranteed availability of every upstream service.

## 🔎 Search engine optimization

- Name-focused title and description, canonical URL and explicit indexing directives.
- Connected Schema.org Person, WebSite and ProfilePage structured data.
- Open Graph and Twitter Card metadata for social sharing.
- XML sitemap and crawler guidance file. GitHub Pages project-site robots.txt is not a substitute for domain-root crawler rules.
- Google Search Console ownership verification, indexing and Lighthouse scores require independent checks.

## 🚀 Deployment

GitHub Pages serves the main branch. The site uses versioned frontend asset URLs and can retrieve refreshed public data from raw GitHub endpoints. External embeds may be restricted by their hosting providers; direct launch links remain available.

---

<div align="center">

**Built by Abhilash Chary**

</div>
