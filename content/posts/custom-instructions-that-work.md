---
title: "How to Write Custom Instructions That Actually Change the Output"
description: "Most custom instruction boxes get filled once and ignored. A four-part structure (role, context, format, boundaries) makes the assistant follow them."
date: 2026-12-10
slug: "custom-instructions-that-work"
tags: ["prompting", "chatgpt", "claude", "productivity"]
categories: ["AI Tools"]
draft: false
---

Most people fill in a custom instructions box once, in a hurry, and then wonder why
the assistant still writes in the same generic voice a month later. The problem is
rarely the model. It is that the instructions describe what you *like* instead of
what the assistant must *do*.

This guide covers a structure that survives contact with real work: four parts, in a
fixed order, that you can paste into any assistant that supports persistent
instructions.

## What custom instructions can and cannot do

Persistent instructions are a standing brief. They travel with every conversation,
so they are the right place for things that never change:

- who the output is for
- the house style you always want
- formats you always need, such as a table or a bullet list
- topics the assistant should refuse or flag

They are the wrong place for facts that change weekly, one-off research tasks, or
anything you would not want applied to *every* message. Those belong in the prompt
itself, not in the settings.

### Where to find the box

In most assistants the field lives under **Settings → Personalization**,
**Custom instructions**, or a profile menu. Some tools call it a "system prompt" or
"project instructions". The wording differs, but the idea is the same: text that
applies to every conversation you start.

If a tool only supports per-project instructions, create one project per recurring
job and keep each set of instructions short.

## The four-part structure

Write the four blocks below in this order. Each one answers a different question,
and the order matters: the assistant needs to know its role before it can apply a
format rule sensibly.

| Block | The question it answers | What to write |
| --- | --- | --- |
| Role | Who am I talking to? | The job title and the audience, in one line |
| Context | What do you already know? | Stable background: product, industry, skill level |
| Format | What should the output look like? | Default length, structure, and what to avoid |
| Boundaries | What must never happen? | Claims to avoid, tone to skip, topics to flag |

Keep the whole thing short; roughly 250 words is a sensible ceiling. Long
instruction blocks are harder to follow consistently, and when a rule gets skipped
you cannot easily tell which one.

## A template you can paste

```text
ROLE
You are a [job title] writing for [audience]. They are [level of expertise]
and they care most about [outcome].

CONTEXT
- What we do: [one sentence]
- Terms we use internally: [list]
- My level: [beginner / intermediate / expert]

FORMAT
- Default to [length] with [structure, e.g. short paragraphs and one H2]
- Use a table when comparing three or more options
- No preamble, no restating my question

BOUNDARIES
- Never invent statistics, prices, or quotes
- If a fact is uncertain, say so in one line and continue
- Skip phrases like "in today's fast-paced world"
```

### Filling it for three common jobs

| Job | Role line | Format rule that matters most |
| --- | --- | --- |
| Client email drafts | "a senior account manager writing to a long-term client" | One paragraph, no greeting fluff, end with a single clear ask |
| Code review | "a staff engineer reviewing a pull request" | Quote the line, then explain the risk, then the fix |
| Research summaries | "an analyst briefing an executive who has two minutes" | Five bullets maximum, each with a number or a name |

Notice that none of these describe a personality. They describe output. That is the
difference between instructions that stick and instructions that get ignored.

## Three mistakes that cancel the benefit

1. **Writing a biography instead of a brief.** "I am a busy professional who values
   clarity" tells the assistant nothing it can act on. "Answer in under 120 words"
   does.
2. **Stacking contradictions.** Asking for "thorough, exhaustive detail" in one line
   and "keep it short" in the next leaves the model to break the tie at random. Pick
   one default and override it in the prompt when you need to.
3. **Pasting in rules you cannot check.** If you cannot tell whether the rule was
   followed by reading the output, the rule is decoration. Delete it.

## Test it with one real task

After you save the instructions, open a fresh conversation and give the assistant a
task you have done before. Compare the new output with the old one and ask three
questions:

- Did the format match without me asking?
- Did it avoid the phrases I banned?
- Could I have gotten this result by editing a generic draft in less time?

If the answer to the third question is yes, your instructions are not specific
enough yet. Tighten the format block first, because it produces the most visible change.

Then leave it alone for a week. The instinct to keep tweaking is the reason most
people never find out whether version one worked.

## What to do next

Open your assistant's custom instructions settings now and replace whatever is there
with just the format block. Run one task you do every week, and only add the other
three parts once that block is changing the output.

---

*Related: [how to use ChatGPT Projects to keep your work separate](/chatgpt-projects-guide/) and [how to build a prompt library you will still use](/prompt-library-that-gets-used/).*
