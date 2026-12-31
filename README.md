# Practical AI

An English-language static blog about AI assistants and digital tools, built with
**Hugo** and configured for one-click deployment on **Cloudflare Pages**. The theme
is custom (no external theme or Node dependency), includes everything Google AdSense
asks for at review time, and is ready for a Markdown-only writing workflow.

```
Hugo 0.172.0 (extended not required)  ·  no Node, no npm  ·  build time < 1s
```

---

## 1. Local development

Install Hugo (any one of these):

```bash
# macOS
brew install hugo
# Windows
winget install Hugo.Hugo.Extended
# Linux, no package manager: single binary from GitHub releases
```

Preview with live reload, drafts included:

```bash
cd ai-tools-blog
hugo server -D
# → http://localhost:1313/
```

Production build (this is exactly what Cloudflare runs):

```bash
hugo --gc --minify
```

### Verified build

```
hugo v0.172.0
Pages 30 · Static files 3 · Build 0.7s
0 warnings, 0 errors
public/ : 25 HTML pages, sitemap.xml, robots.txt, ads.txt, index.xml (RSS)
```

---

## 2. Deploy on Cloudflare Pages

1. Push this folder to a GitHub repository (e.g. `ai-tools-blog`).
2. Cloudflare dashboard → **Workers & Pages → Create → Pages → Connect to Git** →
   pick the repository.
3. Use these settings:

| Setting | Value |
| --- | --- |
| Framework preset | **Hugo** (or *None*) |
| Build command | `hugo --gc --minify` |
| Build output directory | `public` |
| Root directory | `/` (leave default) |
| Environment variable | `HUGO_VERSION` = `0.172.0` |

`HUGO_VERSION` matters: without it Cloudflare may install an older Hugo from its
image, and this config uses `locale` (Hugo 0.158+). Add it under
**Settings → Environment variables → Production (and Preview)**.

Every push to the production branch rebuilds and deploys in about 30 seconds. Pull
requests get a preview URL automatically.

### Custom domain

Pages → your project → **Custom domains → Set up a domain**. After the domain is
live, change `baseURL` in `hugo.toml` to that address and push again — canonical
URLs, Open Graph URLs, the sitemap and `robots.txt` all follow from it.

---

## 3. Project structure

```
ai-tools-blog/
├── hugo.toml                  # site name, URL, author, AdSense IDs — edit here
├── archetypes/default.md      # template used by `hugo new content`
├── content/
│   ├── _index.md              # home page intro
│   ├── about.md
│   ├── contact.md
│   ├── privacy.md             # AdSense-ready privacy policy
│   ├── disclaimer.md
│   └── posts/
│       ├── _index.md
│       ├── custom-instructions-that-work.md   # demo post (replace or delete)
│       └── prompt-library-that-gets-used.md   # demo post (replace or delete)
├── layouts/
│   ├── _default/
│   │   ├── baseof.html        # <html> shell
│   │   ├── single.html        # post / page
│   │   ├── list.html          # /posts/ and tag/category term pages
│   │   ├── terms.html         # /tags/ and /categories/ index
│   │   └── _markup/           # heading anchors, tables, images, external links
│   ├── partials/              # head (meta/OG/schema), header, footer, cards, ads
│   ├── index.html             # home page
│   ├── 404.html
│   ├── robots.txt
│   └── shortcodes/            # {{< email >}}, {{< ad >}}
├── assets/
│   ├── css/main.css           # theme (light/dark, responsive, prose styles)
│   ├── css/chroma.css         # code syntax colours
│   └── js/theme.js            # theme switch, mobile menu, copy button, TOC spy
├── static/
│   ├── ads.txt                # AdSense authorisation (template)
│   ├── _headers               # Cloudflare cache + security headers
│   └── favicon.svg
└── README.md
```

`public/` and `resources/` are build output and are already in `.gitignore`.

---

## 4. Writing a post

Create the file (or copy an existing post):

```bash
hugo new content posts/my-new-post.md
```

Frontmatter is YAML and is a fixed contract — keep these keys:

```yaml
---
title: "How to Write Custom Instructions That Actually Change the Output"
description: "One or two sentences used as the meta description and in post cards."
date: 2026-12-10
slug: "custom-instructions-that-work"
tags: ["prompting", "chatgpt", "productivity"]
categories: ["AI Tools"]
draft: false
---
```

| Key | Required | Notes |
| --- | --- | --- |
| `title` | yes | The H1. 50–65 characters is the sweet spot for search. |
| `description` | yes | 140–160 characters. Becomes the meta description and the card text. |
| `date` | yes | `YYYY-MM-DD`. Controls ordering and the visible date. |
| `slug` | yes | URL path: `slug: my-post` → `/my-post/`. Lowercase, hyphens only. |
| `tags` | yes | Array. Creates `/tags/<tag>/` pages. 2–5 tags per post. |
| `categories` | yes | `["AI Tools"]` or `["Workflow"]`. Creates `/categories/<name>/`. |
| `draft` | yes | `true` = hidden from builds unless `-D`. Set `false` to publish. |
| `image` | optional | Absolute URL or `/images/x.png`. Used for Open Graph. |

Body rules that the layout supports out of the box:

- `##` and `###` headings are auto-linked and feed the table of contents (sidebar on
  desktop, collapsible block on mobile).
- Fenced code blocks get syntax colouring and a **Copy** button.
- Tables are wrapped so they scroll sideways on phones instead of breaking the page.
- Images render with `loading="lazy"`; if the image has a title, it becomes a caption.
- External links open in a new tab with `rel="noopener noreferrer"`.

Write in Markdown and push — Cloudflare rebuilds automatically.

Before every push, follow [`docs/POST-QUALITY-CHECKLIST.md`](docs/POST-QUALITY-CHECKLIST.md)
and run the checks:

```bash
python3 scripts/check_posts.py   # frontmatter, links, length, markers, AI-tell scan
hugo --gc --minify               # must finish with 0 errors
python3 scripts/check_posts.py --built public   # every published post is in the build
```

---

## 5. Site identity — one file

Everything user-facing lives in `hugo.toml`:

```toml
baseURL     = "https://readpracticalai.com/"       # change to the live domain
title       = "Practical AI"                     # header, footer, titles
description = "Practical guides to settings …"     # meta description + hero deck
heroTitle   = "Get more out of the AI tools you already use."
author      = "James J."                            # byline, structured data
contactEmail = "sangtaej79@gmail.com"              # Contact page + Privacy Policy
```

`contactEmail` is the address shown on **Contact** and in the **Privacy Policy** — a
real, monitored inbox is required for AdSense review. Change it once and both pages
update.

The favicon letter comes from the first character of `title`, so it reads `P`
now; the glyph itself is fixed in `static/favicon.svg` — edit that file if the name
changes again.

---

## 6. AdSense checklist

Already built in:

- **Home / About / Contact / Privacy Policy** in the top nav and the footer, plus a
  **Disclaimer** page in the footer.
- **Privacy Policy** with the Google/AdSense third-party cookie disclosure (current
  Google wording), personalisation opt-out links (Google Ads Settings, aboutads.info,
  NAI, Your Online Choices), EEA/UK/Swiss consent wording, US state privacy rights,
  children's privacy, retention and contact sections.
- **`/robots.txt`** with a sitemap line, and automatic **`/sitemap.xml`** (tag and
  category listing pages are left out of it on purpose and carry `noindex, follow`).
- **Canonical, description, Open Graph, Twitter card** and **JSON-LD** (`BlogPosting` +
  `BreadcrumbList` on posts, `WebSite` on the home page) generated from frontmatter.
- **`/ads.txt`** placeholder.
- An **AdSense loader and in-article ad unit** that render *nothing* until IDs are set.

Before you apply (or before adding this site to an existing AdSense account):

1. **Set `contactEmail`** to a real inbox you check.
2. **Delete or replace the two demo posts** if they no longer fit. AdSense rejects
   sites whose content looks thin or templated; 15–25 original posts is a realistic
   target.
3. **Paste your publisher ID** into `hugo.toml` and push. This only adds the AdSense
   loader script and the `google-adsense-account` meta tag — no ad units render while
   `adsenseSlot` is empty — and it is what AdSense uses to verify the site:

```toml
adsenseClient = "ca-pub-1234567890123456"   # AdSense → Account → Account information
adsenseSlot   = ""                          # leave empty for now
```

4. **Update `static/ads.txt`**: replace `pub-0000000000000000` with your own `pub-…`
   ID (same digits as `adsenseClient`, without `ca-`) and delete the leading `# `.
5. **Add the site in AdSense** (Sites → Add site), request review, and wait. Review
   typically takes a few days to a few weeks.

After the site is approved:

- Turn on **Auto ads** in AdSense (works with the loader alone), and/or
- Create an in-article display unit in AdSense (Ads → By ad unit), and paste its slot
  ID into `adsenseSlot`. Ads then appear after each post's body. `{{< ad >}}` can be
  added inside any post for an extra unit.

> An AdSense account approved for another site does not cover this domain
> automatically: each new domain is added and reviewed separately under Sites.

## 7. Notes

- **No Node.js.** Hugo renders everything; there is nothing to `npm install` and no
  lockfile to keep in sync.
- **Dark/light mode** follows the OS by default; the header button overrides it and
  remembers the choice in `localStorage`.
- **Caching.** `static/_headers` gives `/assets/*` a one-year immutable cache.
  Fingerprinted filenames make that safe.
- **Security headers.** `_headers` sets `nosniff`, `SAMEORIGIN`, HSTS and a
  Permissions-Policy. No CSP is set on purpose: a strict CSP will block AdSense.
- **RSS** is at `/index.xml` and linked in the footer.
- **Version pinning.** The site is tested on Hugo 0.172.0; `HUGO_VERSION` in Cloudflare
  must match or exceed 0.158 for the `locale` key in `hugo.toml`.
