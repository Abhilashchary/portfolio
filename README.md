# Portfolio — V4

[Live website](https://abhilashchary.github.io/portfolio/)

Static HTML portfolio with cinematic styling, nine flagship projects, eight viewport-loaded live applications and public GitHub repository carousel.

## Structure

- `index.html`: static content and project cards.
- `css/site.css`: consolidated theme and responsive layout.
- `js/main.js`: filters, résumé, statistics and iframe loading.
- `js/repositories.js`: public GitHub carousel and cache fallback.
- `data/projects.json`: project configuration snapshot; keep in sync with HTML.
- `stats.json`: last recorded platform statistics.
- `scripts/`: synchronization and static validation.
- `tests/`: browser smoke tests.

## Local development

Run `python3 -m http.server 8000` and open localhost:8000. Run `python3 scripts/validate.py` for static checks.

## Data refresh

GitHub, Codeforces and LeetCode are attempted every six hours; CodeChef, Smart Interviews and private counts remain manual. Public repository cache contains only public metadata. No private source or credentials should be published. External applications may block embedding; launch links remain available.

## Deployment

GitHub Pages serves main. Scheduled data is also fetched from raw GitHub to avoid dependence on bot-triggered Pages builds.
