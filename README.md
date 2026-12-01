# Hossain Labs

Portfolio and blog of Md Sajid Hossain, Modern Workplace & Data Security Engineer.
Live at https://hossainlabs.pages.dev (Cloudflare Pages, deployed from the `main` branch).

## Folders

- `public/` is the finished website. Cloudflare Pages serves this folder as it is (no build command).
- `content/posts/<slug>.html` holds each article body. `content/posts.json` lists every article with its title, description, dates and topics.
- `builder/` holds the Python script that turns `content/` into `public/`, plus the CSS, JavaScript, fonts and images.
  - `builder/content.py`: home page text, contact links, topics and site settings.
  - `builder/static/`: files copied to the site root unchanged (Google Search Console verification file).

## Add a new article

1. Write the article body as HTML in `content/posts/<new-slug>.html` (use `<h2 id="...">` for sections so they show in "On this page").
2. Add an entry at the top of `content/posts.json` with `slug`, `title`, `description`, `published`, `updated` and `topics` (topic names from `builder/content.py`).
3. Rebuild and push:

```
python3 builder/build.py
git add -A && git commit -m "Add article: <title>" && git push
```

Cloudflare Pages redeploys the site a minute or two after each push.
