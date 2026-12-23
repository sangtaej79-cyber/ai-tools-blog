---
title: "Custom Instructions for ChatGPT and Claude That Actually Work"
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

The field has a different name in each assistant. At the time of writing:

| Assistant | Where the box is | Official guide |
| --- | --- | --- |
| ChatGPT | **Settings → Personalization**, with customization switched on, then the **Custom instructions** field | [OpenAI help](https://help.openai.com/en/articles/8096356) |
| Claude | **Settings → Your Claude → Instructions** (older layouts show it under **Account** as "Instructions for Claude") | [Claude help](https://support.claude.com/en/articles/10185728) |

Some tools call it a "system prompt" or "project instructions". The wording differs,
but the idea is the same: text that applies to every conversation you start.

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

![Four stacked blocks in order: role, context, format, and boundaries, each with the question it answers](/images/posts/custom-instructions-four-parts.svg "The four blocks, in the order the assistant needs them")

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

### One filled-in example

Here is the template completed for the first job in the table, so you can see how
little each block needs. Every line is something you could check by reading a draft.

```text
ROLE
You are a senior account manager writing to clients who have worked with us
for more than a year. They are busy and they care most about clear next steps.

CONTEXT
- What we do: we run paid search campaigns for small online shops
- Terms we use internally: "refresh" means new ad copy, "audit" means a full account review
- My level: expert, so skip basic explanations

FORMAT
- Default to one paragraph under 120 words
- End with exactly one question or request
- No greeting line beyond "Hi [name],"

BOUNDARIES
- Never promise results, rankings, or dates I did not give you
- Do not apologise unless I say we made a mistake
```

The context block is the one people tend to overfill. Keep it to facts that change how
the answer should be written. Your company history does not; the fact that the reader
is an expert does.

## Three mistakes that cancel the benefit

1. **Writing a biography instead of a brief.** "I am a busy professional who values
   clarity" tells the assistant nothing it can act on. "Answer in under 120 words"
   does.
2. **Stacking contradictions.** Asking for "thorough, exhaustive detail" in one line
   and "keep it short" in the next leaves the model to break the tie at random. Pick
   one default and override it in the prompt when you need to.
3. **Pasting in rules you cannot check.** If you cannot tell whether the rule was
   followed by reading the output, the rule is decoration. Delete it.

## When an instruction gets ignored

Sooner or later a rule you wrote will be skipped. Before rewriting the whole block,
work out which of these four causes applies. Each one has a different fix.

| What you see | Likely cause | Fix |
| --- | --- | --- |
| The rule is followed in short chats but not long ones | The conversation has grown and older context carries less weight | Start a fresh chat for each new task |
| Two rules seem to fight | A contradiction, such as "detailed" and "brief" | Delete one and state the default plainly |
| The rule is followed loosely | It is vague, such as "be concise" | Replace it with something countable, such as "under 150 words" |
| The prompt asked for the opposite | Your message overrode the standing instruction | Expected behaviour; change the prompt, not the settings |

The last row matters. Most assistants treat what you type in the moment as more
specific than the standing brief, which is usually what you want. If you keep
overriding the same rule, that rule is the wrong default and should change.

If none of these fits, [why ChatGPT ignores your custom instructions](/chatgpt-ignoring-custom-instructions/)
walks through a one-line test and the settings that can override them.

### Write rules as positive instructions

"Use plain words a new hire would understand" is easier to follow than "don't use
jargon". A positive rule tells the assistant what to produce instead of only what to
avoid. Keep the "never" lines for the boundaries block, where they belong, and phrase
the format block as things to do.

## Keep one copy outside the settings box

Paste your instructions into a plain text file as well, with a date at the top. Then,
when you change a line, you still have the version that worked.

Settings boxes do not
keep a history, and after three edits most people cannot remember what they changed or
why. The same filing habit is covered in more detail in the guide to
[building a prompt library you will still use](/prompt-library-that-gets-used/).

If you use separate projects for different clients or jobs, keep one file per project.
The [ChatGPT Projects guide](/chatgpt-projects-guide/) explains how project-level
instructions sit alongside your account-wide ones.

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

*Related: [ChatGPT Projects vs Claude Projects: which to use](/chatgpt-projects-vs-claude-projects/), [what to put in Claude project knowledge](/claude-projects-knowledge/), and [a prompt that turns meeting notes into action items](/meeting-notes-action-items/).*
