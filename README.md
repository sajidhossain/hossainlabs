# Hossain Labs website

Portfolio and blog of Md Sajid Hossain, Modern Workplace & Data Security Engineer.

- `public/` is the finished website. Cloudflare Pages serves this folder (no build command).
- `builder/` holds the Python script that builds `public/` from `data/hossainlabs-content.json` (the Blogger export) and `builder/content.py` (home page text).
- Article URLs are `/blog/<slug>/`, with no year or month. Old Blogger URLs map to new ones in `data/url-map.json`.

Rebuild after changing content:

```
pip install beautifulsoup4
SITE_URL=https://hossainlabs.pages.dev python3 builder/build.py
```
