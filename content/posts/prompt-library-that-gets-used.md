---
title: "Build a Prompt Library for ChatGPT and Claude That Lasts"
description: "A prompt library fails for one reason: it is easier to rewrite a prompt than to find one. Fix the filing system first, then the prompts."
date: 2026-12-05
slug: "prompt-library-that-gets-used"
tags: ["prompting", "chatgpt", "claude", "workflow"]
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

## A simple structure to start with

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

The `Output` line does more work than it looks. Anthropic's [prompt engineering
overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)
says that before you tune a prompt, you need a clear definition of success and a way
to test against it. The `Output` line is that definition in one sentence. When a
result misses it, fix the prompt and update `Last changed`.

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

### Mark the parts that change

Most saved prompts have a fixed part and a part you swap each time. Put the
changing parts in square brackets with a plain label, and keep them near the end of
the prompt. When you paste it, you only have to scan for brackets, and nothing
important gets left at a placeholder.

| Placeholder style | Example | Good for |
| --- | --- | --- |
| Labelled bracket | `[client name]` | Short values you type in |
| Bracket at the end | `Email: [paste here]` | Long text you paste in one go |
| Choice list | `[formal / friendly]` | Tone or length that varies between jobs |

Keep it to three placeholders or fewer. A prompt with eight blanks is a form, and
people skip forms.

![Diagram of one prompt file: a verb-object file name, a five-line header, and the prompt in one code block](/images/posts/prompt-library-file-anatomy.svg "One file, three parts: name, header, prompt")

## Where to keep the files

The structure above works in any tool that stores plain text and searches file
names. Pick the one you already open every day, because a library in a tool you
visit once a week will not get used.

| Where | Strength | Watch out for |
| --- | --- | --- |
| A folder of text files (synced drive) | Fast search by file name, works offline, easy to back up | No sharing controls beyond the drive itself |
| A notes app | Already open on your phone and laptop | Some apps search code blocks poorly; test before you commit |
| A shared document | Easy for a team to read | One long page is slow to scan; split by job |
| Saved prompts inside an AI tool | One click from the chat box | Locked to that tool; keep a copy elsewhere |

Whatever you choose, keep a second copy as plain text. Tools change, and a folder of
`.md` files opens anywhere.

## Turn a good chat into a saved prompt

The best prompts are not written for the library. They come out of a chat that went
well. When that happens, take two minutes before you close the tab:

1. Scroll back and copy your first message plus any correction you had to make
   ("shorter", "keep the dates exact").
2. Merge the corrections into the original prompt as rules, so next time you do not
   need them.
3. Replace the specific details with placeholders.
4. Add the five-line header and save it under a `verb-object.md` name.

Step 2 is where the value is. A prompt that already contains the fixes you
would otherwise type again is better than the one you started with.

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

### Sharing the library with a team

If more than one person uses the folder, add one line to the header: `Owner:` and a
name. The owner is the only person who edits that prompt; everyone else suggests
changes to them. Without an owner, two people improve the same prompt in different
directions and the file ends up with neither version.

Rules that apply to every prompt in a folder, such as a client's style guide, do not
belong in each file. Put them in the assistant's standing settings instead, using the
structure in [how to write custom instructions that actually change the
output](/custom-instructions-that-work/). If your tool supports projects, the
[ChatGPT Projects guide](/chatgpt-projects-guide/) shows how to give each client its own
space with those rules attached.

## What to do next

Pick the one prompt you have retyped most often this month. Save it as a
`verb-object.md` file with the five-line header, and use it from the file the next
time instead of rewriting it.

---

*Related: [how to write custom instructions that actually change the output](/custom-instructions-that-work/), [ChatGPT Projects vs Claude Projects: which to use](/chatgpt-projects-vs-claude-projects/), and [a prompt that turns meeting notes into action items](/meeting-notes-action-items/).*
