# Post quality checklist

Posts are published straight to `main` without a human review, so every post must
pass this list before it is pushed. Run `python3 scripts/check_posts.py` and
`hugo --gc --minify` at the end; both must finish without errors.

## 1. Topic and search intent
- Choose the topic from fresh research right before writing, following the steps in
  docs/TOPIC-QUEUE.md. Its `todo` rows are fallback ideas, not an order.
- Check `content/posts/` first: no second post on the same query.
- Write down the one query the post answers (e.g. "how to use chatgpt projects").
- **One reader, one takeaway (owner's rule, 2027-01-02).** Before drafting, write one
  sentence: "For <who>, this post gives <one thing they can do after reading>." Do not
  print it in the post. Log it in the status cell of docs/TOPIC-QUEUE.md as
  `for: <who> -> <takeaway>`, and before publishing check that the post delivers it.
- Answer that query in the first screen: a 1-paragraph problem, then a short
  "Quick setup" / "Short answer" list. Details come after.

## 2. Facts and sources
- Every claim about a product's settings, menus, limits, or plans comes from the
  vendor's official help pages, fetched while writing. If the official page cannot be
  reached, use only points that at least two independent, recent guides agree on, and
  leave out numbers that change often (file limits, prices, quotas).
- No invented anecdotes, test results, benchmarks, or screenshots.
- Never say or imply that we tested, tried, or used something ("tested", "we found",
  "holds up", "proven") unless it really happened. Telling the reader to test is fine.
- A published post contains no `[VERIFY]`, `[ADD SCREENSHOT]`, or `TODO` markers
  (the check script fails on them). If something cannot be confirmed, cut it.
- Use "at the time of writing" for anything that changes, and name the official
  page the reader should check.
- **Latest state only (owner's rule, 2026-12-18).** Write against the product as it is
  on the publish day, not as you remember it. Before writing, open the current official
  help pages for every menu path, feature name, plan, and limit in the post. Menus get
  renamed often (example: Claude's account instructions are now under
  Settings > Your Claude > Instructions, while older guides show another path). If a feature was renamed,
  retired, or changed, write about the current version; if the topic no longer makes
  sense, mark it `skipped: <reason>` in the queue.
- Link the official page you used for each product fact (at least one link per post),
  and add one line near the top: `*Checked against official docs: <Month YYYY>.*`

## 3. Structure
- Frontmatter matches the spec: title, description (120-160 chars), date, slug,
  tags, categories ("AI Tools" or "Workflow"), draft: false.
- **Title states what the reader gets, in plain words (owner's rule, 2027-01-02).**
  Promise only what the body delivers: no hype, no stretching the title to fit more in.
- `##` / `###` headings, paragraphs of 2-4 sentences, prompts in ```` ```text ```` blocks.
- At least one table where options or trade-offs are compared.
- **Before and after, prompt posts only (owner's rule, 2027-01-02).** When a post teaches
  how to write a prompt or instruction, show the weak and the improved wording side by
  side and label them as an example. Show the prompt text only: no made-up AI replies
  and no claim about how much better the result is.
- An FAQ only when the questions are real and the answers are supported by sources.
  Do not add FAQ structured data (Google no longer shows it for most sites).
- Ends with `## What to do next` and one concrete action, followed by a
  `**Next:** [related post](/slug/)` line that points to the best post to read next.
- Split any paragraph over about 65 words.
- 1,000-1,600 words of prose (code blocks not counted).

## 4. Visuals
- Every post gets exactly one original diagram: a simple SVG file in
  `static/images/posts/`, white background, about 600px wide with 15-22px text so it
  stays readable on a phone, and descriptive alt text. Use only facts from the post.
  See the existing files there for the style.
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
- `python3 scripts/check_posts.py --built public` right after that build → no ERROR
  lines. Hugo skips future-dated posts without an error, and Cloudflare still reports
  success, so this is the check that the new post's page really exists.
- `date` is today's date in Korea (KST).
