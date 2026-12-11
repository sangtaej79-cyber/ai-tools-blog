---
title: "Build a Prompt Library You Will Still Use in Six Months"
description: "A prompt library fails for one reason: it is easier to rewrite a prompt than to find one. Fix the filing system first, then the prompts."
date: 2026-12-05
slug: "prompt-library-that-gets-used"
tags: ["prompting", "workflow", "productivity"]
categories: ["Workflow"]
draft: false
---

Everyone builds a prompt library. Almost nobody opens it twice. The prompts are
rarely the problem. Retrieval is. If finding the right prompt takes longer than
rewriting it from scratch, the library is already dead.

This is the minimum structure that keeps one usable: short names, one folder per
job, and a fixed five-line header on every file.

## Why most prompt libraries rot

Three patterns show up in nearly every abandoned collection:

- **Named by topic, not by task.** `marketing.md` holds eleven unrelated prompts.
  `rewrite-cold-email.md` gets used.
- **Stored where writing is slow.** A notes app with search that ignores code
  blocks, or a chat history you scroll by hand.
- **No version inside the file.** You improve a prompt, save it, and lose the
  version that worked on that client's voice.

Fix those three and the library starts paying for itself in a week.

## The structure that holds up

One folder per recurring job, one file per prompt, nothing nested deeper than that:

```text
prompts/
├── writing/
│   ├── tighten-newsletter.md
│   └── rewrite-client-email.md
├── engineering/
│   ├── review-pull-request.md
│   └── explain-stack-trace.md
└── research/
    ├── summarise-for-exec.md
    └── compare-vendors.md
```

Filenames are the search index. Write them as `verb-object.md` and never rename a
file to "final" or "v2". Put the version inside.

### The five-line header

Every file opens with the same five fields, so your eyes land in the same place:

```markdown
# rewrite-client-email
Use when: a client email needs to be warmer without getting longer
Model: any chat model
Input: the draft + the client's last message
Output: one paragraph, under 90 words, one ask
Last changed: 2026-12-05
```

That is the whole system. It takes ninety seconds per prompt and it is the
difference between a library and an archive.

## Keep the prompt itself in one block

Below the header, paste the prompt as a fenced code block. Two reasons: chat
interfaces that render markdown will not mangle it, and you can copy the entire
block in one click instead of hunting for selectable text.

```text
Rewrite the email below for a client who has been with us for three years.

Rules:
- Keep every commitment exactly as written. Do not soften dates.
- Warm, direct, no apology padding.
- One paragraph, under 90 words, ending with a single clear ask.

Email:
[paste here]
```

## A test for whether a prompt belongs

Before saving, ask: *will I run this again within a month?* If not, leave it in the
chat history and move on. A library of forty half-used prompts slows you down more
than no library at all.

| Prompt type | Worth saving? | Why |
| --- | --- | --- |
| Recurring format conversion | Yes | Same input shape every time |
| One-off research question | No | Facts change, format does not repeat |
| Style rules for a client | Yes | Long-lived and tedious to restate |
| Brainstorm for a single launch | No | Not reusable after the launch |

## Review it once a quarter

Open the folder, sort by the `Last changed` field, and delete anything you have not
touched in three months. A prompt library earns its keep by staying small enough to
scan in one screen per folder.

Deleted prompts are not lost work. They were experiments that answered their
question.

## What to do next

Pick the one prompt you have retyped most often this month. Save it as a
`verb-object.md` file with the five-line header, and use it from the file the next
time instead of rewriting it.

---

*Related: [how to write custom instructions that actually change the output](/custom-instructions-that-work/) and [how to use ChatGPT Projects to keep your work separate](/chatgpt-projects-guide/).*
