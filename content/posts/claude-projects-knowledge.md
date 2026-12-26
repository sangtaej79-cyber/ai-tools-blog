---
title: "Claude Projects: What to Put in Project Knowledge (and What to Leave Out)"
description: "Decide which files belong in a Claude project's knowledge base, how to name them, and how to write project instructions so every chat starts informed."
date: 2026-12-11
slug: "claude-projects-knowledge"
tags: ["claude", "projects", "prompting", "workflow"]
categories: ["AI Tools"]
draft: false
---

Claude Projects let you upload files once and have them available in every chat in
that project. The catch is that most people treat the knowledge base like a shared
drive. They drop in every document they own, then wonder why answers pull from the
wrong file or ignore the one that mattered.

What you put in project knowledge decides how good the answers are. This guide
covers what belongs there, what does not, and how to set it up so a new chat starts
with the right context.

### Short answer

1. Make one project per ongoing job, not per topic.
2. Put in **reference material you will use again**: a brief, a style guide, a few
   strong examples, and stable facts.
3. Leave out drafts, one-off files, and anything that changes weekly.
4. Give every file a **descriptive name**, because that is how you will point Claude
   to it.
5. Write short **project instructions** for how to work, and keep facts in the
   knowledge files.
6. Name the file you mean when you ask a question.

## What project knowledge is

According to Anthropic's help center, a project is a self-contained workspace with
its own chat history and knowledge base. You can upload documents, text, and code to
that knowledge base, and Claude uses the content in every chat inside the project.
Projects are available on all plans, and the free plan has a cap on how many projects
you can create.

One detail changes how you should use it: chats inside a project do not share
context with each other. If something matters in more than one chat, it has to live
in the knowledge base or the project instructions. A decision you made in last week's
chat will not carry over on its own.

![Diagram of what a new chat in a Claude project starts with: project instructions and project knowledge, but not decisions from earlier chats](/images/posts/claude-project-new-chat-context.svg "A new chat sees the instructions and the files, not your earlier chats")

### Where to find it

Open **Projects** from the left sidebar, then **+ New Project**. The knowledge base
sits on the right side of the project page, and the **+** button adds files or text.
**Set project instructions** is on the same page. Anthropic notes that Claude cannot
see the project's name and description, so anything you want it to know goes in the
instructions or the files.

This guide describes classic projects. If yours now opens on one conversation with a
list of threads, see [what changed in the new Claude Projects](/new-claude-projects/).
Anthropic's
[help center article on projects](https://support.claude.com/en/articles/9517075-what-are-projects)
tracks the rollout.

## What to put in

Think of the knowledge base as the briefing pack you would hand a new colleague on
day one. It should hold things they would otherwise ask you about every week.

| Put this in | Why it helps |
| --- | --- |
| The project brief or scope | Every answer starts from the same goal and audience |
| A style guide or tone rules with examples | Drafts match your voice without you repeating it |
| Two or three examples of finished work you liked | Showing a good result works better than describing one |
| Stable reference facts: product names, terms, prices that rarely change | Fewer made-up or outdated details |
| A glossary of internal terms | Claude uses your words instead of guessing |
| Templates you fill in often | You ask for "the weekly update template" by name |

A good rule: if you would paste the same text into three different chats, it
belongs in the knowledge base.

### Write one short "about this project" file

Before uploading anything else, create a plain text file called something like
`00-project-overview.txt`. Keep it under a page:

```text
PROJECT OVERVIEW
Goal: [what this project produces]
Audience: [who reads the output, and what they already know]
Current status: [where things stand, updated when it changes]

FILES IN THIS PROJECT
- style-guide.md: tone, banned phrases, formatting rules
- example-good-newsletter-oct.md: a finished piece to match
- product-facts.md: names, features, and terms to use exactly

DECISIONS ALREADY MADE
- [decision and date]
- [decision and date]
```

The file list helps you as much as Claude. When the project grows, it shows what is
already there and stops you uploading a second copy of the same thing. The decisions
section fixes the problem of chats not sharing context with each other.

## What to leave out

More files are not always better. Every file you add is something Claude may draw
from, including when it is the wrong source.

| Leave this out | Better place for it |
| --- | --- |
| Old drafts and half-finished versions | Delete them, or keep only the final one |
| A file you need for one question | Attach it to that chat instead |
| Data that changes every week | Paste the current version into the chat |
| Two files that disagree, such as an old and new price list | Keep only the current one |
| Passwords, customer personal data, anything you would not email | Nowhere in an AI tool |

Contradictions do the most damage. If the knowledge base holds two versions of the
same policy, Claude has no way of knowing which one you meant. Remove the old one
rather than adding a note saying it is out of date.

## Name files so you can point to them

On paid plans, when project knowledge gets close to the model's context limit, Claude
switches on its own to a retrieval mode (RAG, short for retrieval augmented
generation). Instead of reading everything at once, it searches the files and pulls
in the parts that look relevant.

Anthropic says this happens automatically, shows a
visual indicator when it is on, and can expand a project's capacity by up to ten
times.

Anthropic's tips for that mode are practical for any project size:

- Use clear, descriptive file names.
- Group related documents together.
- Name the specific document when you ask a question.

So `brand-voice-rules.md` beats `notes-final-2.docx`. And "Using
`brand-voice-rules.md`, rewrite this intro" gets a more reliable answer than "use my
style". Naming the file costs you a few words and removes the guesswork.

## Instructions versus knowledge

Project instructions and project knowledge do different jobs, and mixing them up is
a common reason a project feels inconsistent.

| | Project instructions | Project knowledge |
| --- | --- | --- |
| Holds | How to work: role, format, rules | What to know: facts, examples, references |
| Length | Short, a few lines to half a page | As long as the material needs |
| Changes | Rarely | When the facts change |
| Example | "Answer in British English, under 200 words" | The full style guide with examples |

Keep the instructions short and specific. The same four-part structure from
[how to write custom instructions that actually change the output](/custom-instructions-that-work/)
works here: role, context, format, and boundaries. A sample for a newsletter project:

```text
You are helping me write a monthly customer newsletter for a small software company.
Read 00-project-overview.txt first in every new chat.
Match the tone in style-guide.md and the structure of example-good-newsletter-oct.md.
Use product names exactly as written in product-facts.md.
If a fact is not in the project files, say so instead of guessing.
Keep each section under 150 words.
```

The second to last line is the most useful. It tells Claude to admit a gap rather
than fill it, which matters most when the knowledge base is the source of truth.

## Keep it current

A knowledge base drifts. Once a month, open the project and spend five minutes on
it:

1. Update the status and decisions in the overview file.
2. Replace any file whose facts have changed, and delete the old version.
3. Remove examples you would no longer hold up as good work.

If you also use ChatGPT, the same habits apply to its version of this feature; see
[how to use ChatGPT Projects to keep your work separate](/chatgpt-projects-guide/).

To decide which tool suits a given job, see
[ChatGPT Projects vs Claude Projects](/chatgpt-projects-vs-claude-projects/).
And if the same prompts keep coming up across projects, store them once in a
[prompt library you will still use](/prompt-library-that-gets-used/) instead of
copying them into every knowledge base.

## What to do next

Open the Claude project you use most, or create one for your most frequent job, and
add a single `00-project-overview.txt` file with the goal, the audience, and a list
of the files you plan to keep. Then delete one file from the knowledge base that you
have not needed in the last month.

**Next:** if the job you picked is a recurring meeting, the prompt in
[turn meeting notes into action items](/meeting-notes-action-items/) makes a good
first file for that project.
