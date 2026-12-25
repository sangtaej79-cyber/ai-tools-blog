#!/usr/bin/env python3
"""Pre-publish checks for content/posts/*.md. No dependencies.

Usage:  python3 scripts/check_posts.py            (all posts)
        python3 scripts/check_posts.py my-slug.md (one post)
        python3 scripts/check_posts.py --built public
            (after `hugo`: also check that every published post is in the build)

Exit code 1 if any ERROR is found. WARN lines are advice.
"""
import datetime, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POSTS = os.path.join(ROOT, "content", "posts")
REQUIRED = ["title", "description", "date", "slug", "tags", "categories", "draft"]
# Same zone as timeZone in hugo.toml; Korea has no daylight saving time.
KST = datetime.timezone(datetime.timedelta(hours=9))
CATEGORIES = {"AI Tools", "Workflow"}
AI_TELLS = [
    "in today's", "fast-paced", "delve", "game-changer", "game changer", "unlock",
    "seamless", "leverage", "robust", "navigate the", "ever-evolving", "landscape",
    "it's important to note", "in conclusion", "moreover", "furthermore",
    "whether you're", "look no further", "elevate", "supercharge", "harness",
]
MARKERS = re.compile(r"\[(VERIFY|ADD SCREENSHOT|TODO)[^\]]*\]", re.I)


def parse(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        return None, text
    fm = {}
    for line in m.group(1).splitlines():
        line = re.sub(r"\s+#.*$", "", line)
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, m.group(2)


def strip_code(body):
    return re.sub(r"```.*?```", "", body, flags=re.S)


def known_urls():
    urls = {"/", "/posts/", "/tags/", "/categories/"}
    for d, _, files in os.walk(os.path.join(ROOT, "content")):
        for f in files:
            if not f.endswith(".md") or f.startswith("_"):
                continue
            fm, _ = parse(os.path.join(d, f))
            if fm and fm.get("slug"):
                urls.add("/" + fm["slug"].strip('"') + "/")
    return urls


def main(args):
    built = None
    if "--built" in args:
        i = args.index("--built")
        if i + 1 >= len(args) or not os.path.isdir(args[i + 1]):
            sys.exit("ERROR --built needs the Hugo output folder, e.g. --built public")
        built = args[i + 1]
        args = args[:i] + args[i + 2:]
    today = datetime.datetime.now(KST).date().isoformat()
    files = [os.path.join(POSTS, a if a.endswith(".md") else a + ".md") for a in args] or sorted(
        os.path.join(POSTS, f) for f in os.listdir(POSTS) if f.endswith(".md") and not f.startswith("_"))
    urls, slugs, errors = known_urls(), {}, 0
    for path in files:
        name = os.path.basename(path)
        out = []
        fm, body = parse(path)
        if fm is None:
            print(f"ERROR {name}: no YAML frontmatter"); errors += 1; continue
        for k in REQUIRED:
            if k not in fm:
                out.append(("ERROR", f"missing frontmatter key '{k}'"))
        desc = fm.get("description", "").strip('"')
        if desc and not 120 <= len(desc) <= 160:
            out.append(("WARN", f"description is {len(desc)} chars (target 120-160)"))
        slug = fm.get("slug", "").strip('"')
        if slug and not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
            out.append(("ERROR", f"slug '{slug}' is not lowercase kebab-case"))
        if slug in slugs:
            out.append(("ERROR", f"slug '{slug}' also used by {slugs[slug]}"))
        slugs[slug] = name
        cats = re.findall(r'"([^"]+)"', fm.get("categories", ""))
        if any(c not in CATEGORIES for c in cats) or not cats:
            out.append(("ERROR", f"categories {cats} must be 'AI Tools' or 'Workflow'"))
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fm.get("date", "")):
            out.append(("ERROR", "date must be YYYY-MM-DD"))
        published = fm.get("draft", "").lower() == "false"
        if published and fm.get("date", "") > today:
            out.append(("ERROR", f"date {fm['date']} is after today in Korea ({today}); Hugo will skip this post"))
        if published and built and not os.path.isfile(os.path.join(built, slug, "index.html")):
            out.append(("ERROR", f"not in the build: {built}/{slug}/index.html is missing, so the live URL would be 404"))

        prose = strip_code(body)
        words = len(re.findall(r"[A-Za-z0-9']+", prose))
        if not 1000 <= words <= 1600:
            out.append(("WARN", f"{words} words (target 1,000-1,600)"))
        if "## What to do next" not in body:
            out.append(("ERROR", "missing '## What to do next' section"))
        if published and MARKERS.search(body):
            out.append(("ERROR", f"unresolved marker in a published post: {MARKERS.search(body).group(0)}"))
        if re.search(r"^# ", prose, re.M):
            out.append(("WARN", "uses a '# ' H1 in the body; the title is already the H1"))
        low = prose.lower()
        tells = [t for t in AI_TELLS if t in low]
        if tells:
            out.append(("WARN", f"AI-sounding phrases: {', '.join(tells)}"))
        dashes = prose.count("—")
        if dashes:
            out.append(("WARN", f"{dashes} em dash(es); prefer a full stop, comma, or colon"))
        first = next((p for p in prose.strip().split("\n\n") if p.strip() and not p.startswith("#")), "")
        if len(first.split()) > 80:
            out.append(("WARN", "opening paragraph over 80 words; get to the problem faster"))
        for para in prose.split("\n\n"):
            if not para.lstrip().startswith(("|", "-", "1.", "!", "#", "*", ">")) and len(re.findall(r"[.!?](\s|$)", para)) > 5:
                out.append(("WARN", f"long paragraph: '{para.strip()[:50]}...'")); break

        for link in re.findall(r"\]\((/[^)\s#]*)", prose):
            target = link if link.endswith("/") or "." in link else link + "/"
            if "." in os.path.basename(link):
                if not os.path.exists(os.path.join(ROOT, "static", link.lstrip("/"))):
                    out.append(("ERROR", f"file not found in static/: {link}"))
            elif target not in urls and not target.startswith(("/tags/", "/categories/")):
                out.append(("ERROR", f"internal link has no matching page: {link}"))
        internal = len([l for l in re.findall(r"\]\((/[a-z0-9-]+/)\)", prose) if l != "/" + slug + "/"])
        if internal < 2:
            out.append(("WARN", f"only {internal} internal link(s) to other posts/pages (aim for 2+)"))
        for alt in re.findall(r"!\[([^\]]*)\]", prose):
            if len(alt.strip()) < 10:
                out.append(("ERROR", "image without a descriptive alt text"))

        status = "OK  " if not out else ("FAIL" if any(s == "ERROR" for s, _ in out) else "WARN")
        print(f"{status} {name} ({words} words)")
        for s, msg in out:
            print(f"     {s}: {msg}")
            errors += s == "ERROR"
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
