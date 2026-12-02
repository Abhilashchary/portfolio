# House Code Resol | Engineering Portfolio

[Visit the portfolio](https://abhilashchary.github.io/portfolio/) · [GitHub profile](https://github.com/Abhilashchary)

[![Validation](https://github.com/Abhilashchary/portfolio/actions/workflows/validate.yml/badge.svg)](https://github.com/Abhilashchary/portfolio/actions/workflows/validate.yml)
[![Data refresh](https://github.com/Abhilashchary/portfolio/actions/workflows/sync-stats.yml/badge.svg)](https://github.com/Abhilashchary/portfolio/actions/workflows/sync-stats.yml)

A Game of Thrones-inspired static engineering portfolio by Abhilash Chary Vadla, founder of Code Resol.

## Showcase

Nine flagship projects: CSE-E, Virat ERP, Resol Gate, Karmik Pro, Virat Billing Software, CryptoLang, Resol Typer, HyperWeb AI and Secure Image Steganography. Eight viewport-loaded live interfaces, public/private project archive, public repository carousel, coding statistics, résumé viewer and a golden brooch-inspired cursor.

## Appearance

Auto follows the device colour scheme, with manual Light and Dark choices saved locally. Embedded applications control their own appearance.

## Architecture

| Path | Responsibility |
| --- | --- |
| index.html | Static page and generated flagship markup |
| css/site.css | Responsive design and theme palettes |
| js/main.js | Filters, résumé, theme, statistics and lazy embeds |
| js/repositories.js | Public repository carousel and cache fallback |
| data/projects.json | Canonical flagship card configuration |
| data/repositories.json | Scheduled public metadata cache, when generated |
| stats.json | Coding statistics and source timestamps |
| scripts/ | Generation, validation and synchronization |
| tests/ | Desktop, mobile and theme smoke tests |
| .github/workflows/ | Validation and scheduled data refresh |

## Development

Run `python3 -m http.server 8000` and open http://localhost:8000. Edit flagship cards in data/projects.json and run `python3 scripts/build_projects.py` to regenerate static HTML. Run `python3 scripts/build_projects.py --check` and `python3 scripts/validate.py` before committing.

## Automation and privacy

GitHub Actions attempts GitHub, LeetCode and Codeforces refreshes weekly on Sundays. The workflow uses its scoped GitHub token; no credentials are shipped to the browser. CodeChef, Smart Interviews and private counts remain manual. Public metadata only is cached. Private source and confidential records must not be published. Live links are retained when external sites block embedding.

## Deployment

GitHub Pages serves main. Raw GitHub data provides a fallback for scheduled updates. Workflow badges show current run status, not a guarantee of every external API's availability.
