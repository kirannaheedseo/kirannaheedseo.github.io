# Kiran Naheed Akhtar: portfolio website

Static website (HTML, CSS and vanilla JavaScript) for GitHub Pages. No build step and no external fonts. Google Analytics loads only after a visitor accepts it.

## Publish

1. Create a public repository named exactly `kirannaheedseo.github.io`.
2. Upload everything in this folder to the root of the `main` branch, including `.nojekyll`.
3. Open Settings > Pages. Set Source to "Deploy from a branch", then `main` and `/ (root)`.
4. Open https://kirannaheedseo.github.io/ once the deployment finishes.
5. Add the address to Google Search Console and submit `sitemap.xml`.

The canonical URL, social image, structured data, sitemap and robots.txt all use `https://kirannaheedseo.github.io/`. If you use a different repository name or a custom domain, replace that address in `index.html`, `robots.txt` and `sitemap.xml`. Links in `404.html` start from the domain root.

## Update

- Text, links and structured data: `index.html`
- Service page: `technical-seo-mortgage-brokers/index.html`
- Case studies: `bsl-financial-services-seo-case-study/index.html`, `signs-and-banners-seo-case-study/index.html`
- Colours and layout: `assets/style.css`
- Google Analytics ID and cookie choice: `assets/consent.js` (empty ID means no banner and no tracking). Keep `privacy.html` in step with it.
- After a real content change, update `dateModified` in `index.html` to the real time and `lastmod` in `sitemap.xml`.

## Substack articles (automatic)

`.github/workflows/substack.yml` runs `scripts/update_insights.py` twice a day (10:47 and 18:47 UTC). It shows the latest four public articles between the `substack:start` and `substack:end` comments in `index.html`: title, cover, summary, date and link, never the full text. Do not edit between those comments by hand.

- To run it straight away: Actions > Show new Substack articles > Run workflow.
- GitHub can pause scheduled workflows in a public repository after 60 days without activity. If that happens, open Actions and enable it again.
