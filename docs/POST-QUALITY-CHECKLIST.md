# Post quality checklist

Posts are published straight to `main` without a human review, so every post must
pass this list before it is pushed. Run `python3 scripts/check_posts.py` and
`hugo --gc --minify` at the end; both must finish without errors.

## 1. Topic and search intent
- Check `content/posts/` first: no second post on the same query.
- Write down the one query the post answers (e.g. "how to use chatgpt projects").
- Answer that query in the first screen: a 1-paragraph problem, then a short
  "Quick setup" / "Short answer" list. Details come after.

## 2. Facts and sources
- Every claim about a product's settings, menus, limits, or plans comes from the
  vendor's official help pages, fetched while writing. If the official page cannot be
  reached, use only points that at least two independent, recent guides agree on, and
  leave out numbers that change often (file limits, prices, quotas).
- No invented anecdotes, test results, benchmarks, or screenshots.
- A published post contains no `[VERIFY]`, `[ADD SCREENSHOT]`, or `TODO` markers
  (the check script fails on them). If something cannot be confirmed, cut it.
- Use "at the time of writing" for anything that changes, and name the official
  page the reader should check.

## 3. Structure
- Frontmatter matches the spec: title, description (120-160 chars), date, slug,
  tags, categories ("AI Tools" or "Workflow"), draft: false.
- `##` / `###` headings, paragraphs of 2-4 sentences, prompts in ```` ```text ```` blocks.
- At least one table where options or trade-offs are compared.
- An FAQ only when the questions are real and the answers are supported by sources.
  Do not add FAQ structured data (Google no longer shows it for most sites).
- Ends with `## What to do next` and one concrete action.
- 1,000-1,600 words of prose (code blocks not counted).

## 4. Visuals
- Original diagrams only: simple SVG files in `static/images/posts/`, white
  background, readable at 720px wide, descriptive alt text.
- No fake screenshots or UI mock-ups that look like the real product.

## 5. Links
- 2+ internal links to related posts, written as `[descriptive text](/slug/)`.
- Add a link back to the new post from at least one older related post.
- External links only to the official source or a clearly reputable page.

## 6. Final scan
- No AI-sounding phrases (the script lists common ones) and no em dashes.
- Read the opening aloud: it must state the reader's problem in plain words.
- `python3 scripts/check_posts.py` → no ERROR lines.
- `hugo --gc --minify` → 0 errors, 0 warnings.
