# Kiran Naheed Akhtar: portfolio website

Static website (HTML, CSS and vanilla JavaScript) for GitHub Pages. No build step, no external fonts, no tracking.

## Publish

1. Create a public repository named exactly `kirannaheedseo.github.io`.
2. Upload everything in this folder to the root of the `main` branch, including `.nojekyll`.
3. Open Settings > Pages. Set Source to "Deploy from a branch", then `main` and `/ (root)`.
4. Open https://kirannaheedseo.github.io/ once the deployment finishes.
5. Add the address to Google Search Console and submit `sitemap.xml`.

The canonical URL, social image, structured data, sitemap and robots.txt all use `https://kirannaheedseo.github.io/`. If you use a different repository name or a custom domain, replace that address in `index.html`, `robots.txt` and `sitemap.xml`. Links in `404.html` start from the domain root.

## Update

- Text, links and structured data: `index.html`
- Colours and layout: `assets/style.css`
- After a real content change, update `dateModified` in `index.html` and `lastmod` in `sitemap.xml`.
