---
title: "How to Use ChatGPT Projects to Keep Your Work Separate"
description: "Set up ChatGPT Projects so each ongoing job keeps its own instructions, files, and memory, without one client's context leaking into the next."
date: 2026-12-11
slug: "chatgpt-projects-guide"
tags: ["chatgpt", "projects", "workflow", "productivity"]
categories: ["AI Tools"]
draft: false
---

If you use ChatGPT for more than one kind of work, your chat history turns into a
pile. A tone rule you gave for one client shows up in another client's draft, the
file you need was uploaded three weeks ago in a chat you cannot find, and every new
conversation starts with you pasting the same background again.

Projects fix this by giving each ongoing job its own space: its own chats, its own
files, and its own instructions. Here is the short version, and the rest of this
guide explains each step.

### Quick setup

1. Make **one project per ongoing job** (a client, a report, a course), not per
   broad topic.
2. Create it from **New project** in the sidebar, then open **•••** →
   **Project settings**.
3. Write **five to ten lines of project instructions**: who the work is for, format
   rules, and what to avoid.
4. Upload **only files you will reuse**, such as a style guide, a brief, and a
   couple of good examples.
5. Use **project-only memory** for client or confidential work.
6. Run one real task you have done before and fix what it got wrong.

## What a project is (and is not)

A project in ChatGPT is a container for related chats. Inside it you can keep:

- **Chats** that belong to the same piece of work
- **Files** the assistant can refer to in any chat in that project
- **Project instructions** that apply only inside that project
- **A memory setting** that controls whether the project can draw on the rest of
  your ChatGPT history

![Diagram of a ChatGPT project with four parts: instructions, files, memory setting, and chats](/images/posts/chatgpt-project-structure.svg "What goes inside a project, and what each part is for")

It is not a separate assistant and it does not run on its own. It is closer to a
folder that also carries a standing brief. The value comes from deciding what goes
in each part, which is what the rest of this guide is about.

Plan details change often. At the time of writing, OpenAI's help article "Projects in
ChatGPT" lists Projects on all ChatGPT plans, including Free, on web and mobile, with
the number of files per project depending on your plan. Check that article for the
current limits before you plan around them.

## One project per ongoing job, not per topic

The most common mistake is making projects for broad topics, such as "Marketing" or
"Work". A topic project collects unrelated chats and ends up with instructions that
try to cover everything, which means they cover nothing well.

Make a project for a job that repeats and has a stable context instead:

| Good project | Why it works | Too broad |
| --- | --- | --- |
| Acme newsletter | Same voice, audience, and format every issue | Marketing |
| Thesis chapter 3 | Same sources and argument across many sessions | School |
| Q1 hiring | Same role, criteria, and templates | HR |
| Home renovation | Same quotes, measurements, and budget | Personal |

A useful test: if you could write one short paragraph that is true for every chat in
the project, the scope is right. If the paragraph needs "except when...", split it.

## Create the project

On the web, look for the **Projects** section in the left sidebar and choose
**New project**. Give it a name, pick an icon and color if you like, and create it.

Once the project exists, open the **•••** menu next to its name and choose
**Project settings** to add instructions. Files can be added from the project page.

On mobile the steps are similar but the menus sit in different places, and they have
moved between app versions. If you cannot find Projects in the app, set the project
up on the web first; it will appear on your phone afterwards.

## Write project instructions as a brief, not a biography

Project instructions apply only to chats inside that project, and inside it they
take priority over your general custom instructions. That makes them the place for
anything specific to this job, while your general custom instructions stay generic.

If you have not set up your general instructions yet, read
[how to write custom instructions that actually change the output](/custom-instructions-that-work/)
first. The same rule applies here: write what the assistant must do, not what you
like.

Keep project instructions short. They apply to every chat in the project, so
every line should earn its place. A structure that holds up:

```text
This project: [one sentence on what the work is and who it is for]

Audience: [who reads the output, what they already know]

Always:
- [format rule, e.g. "Use British spelling."]
- [length rule, e.g. "Drafts under 400 words unless I ask."]
- [source rule, e.g. "Use the style guide file for terminology."]

Never:
- [the mistake you keep correcting]
- [anything off-limits for this client or task]

Files in this project:
- [file name]: [what it is and when to use it]
```

The last block matters more than it looks. Naming each file and saying when it is
relevant helps the assistant pick the right one instead of guessing.

### What belongs in instructions and what belongs in files

| Put it in instructions | Put it in a file |
| --- | --- |
| Rules that apply to every chat | Reference material you look things up in |
| Tone, length, format defaults | Style guides, brand guidelines |
| Things the assistant must never do | Past examples of good output |
| One-line descriptions of each file | Data, transcripts, research notes |

If an instruction starts turning into a page of background, move that background
into a file and leave one line in the instructions pointing to it.

## Add files that will be reused

Only upload files you expect to use across several chats. A one-off document is
better attached to the single chat that needs it. Project files are shared context,
and a project full of stale drafts makes it harder for the assistant to find the
file that matters.

Good candidates:

- A style or terminology guide for the client or publication
- Two or three examples of finished work you were happy with
- A brief or scope document that rarely changes
- Your own reusable prompts for this job (the filing approach in
  [Build a Prompt Library You Will Still Use in Six Months](/prompt-library-that-gets-used/)
  works well here)

When a file is replaced by a newer version, delete the old one from the project.
Two versions of the same brief side by side is an easy way to get answers based on
the wrong one.

## Choose the memory setting deliberately

Projects have two memory modes:

- **Default:** the project can draw on your saved ChatGPT memories and, depending
  on your plan, on chats outside the project.
- **Project-only:** the project uses context from chats inside the same project
  and does not use your saved memories.

The default is convenient for personal projects where your general preferences help.
Project-only is the safer choice for client work, or anything where details from
another job should not appear, which is the whole point of keeping work separate.

Decide on the mode when you create the project, before chats pile up in it. The
memory option is part of the project's settings. Shared projects always use
project-only memory.

If keeping information separate is a legal or contractual requirement for you, do
not rely on the memory setting alone. Check your plan's data controls and your
organization's policy as well.

## Move existing chats in

You do not have to start from zero. Existing chats can be moved into a project by
dragging them from the sidebar onto the project, or by opening the chat's **•••**
menu and choosing **Move to project**. Once moved, the chat follows that project's
instructions and can use its files.

Move only the chats you will continue. Old one-off chats add clutter without adding
context. Chats started with a custom GPT cannot be moved into a project.

## Check that it works

After setup, run one real task you have done before, in a new chat inside the
project. Then check three things:

1. **Did it follow the project rules without being reminded?** If not, the rule is
   probably too vague. Rewrite it so you could tell from the output whether it was
   followed.
2. **Did it use the right file?** If it ignored a file or used the wrong one, add or
   sharpen the one-line description of that file in the instructions.
3. **Did anything leak in from other work?** If a detail from another job appears,
   look at the memory setting.

Fix one thing at a time and re-run the same task, so you can see which change made
the difference.

## Common problems

| Problem | Likely cause | Fix |
| --- | --- | --- |
| Rules ignored in long chats | Instructions too long or contradictory | Cut to the rules you actually check |
| Wrong file used | Files have similar names, no descriptions | Rename files and describe each one in the instructions |
| Old client details appear | Default memory mode | Use project-only memory for client work |
| Project feels cluttered | Too many one-off chats and drafts | Archive finished chats, delete outdated files |

## FAQ

### Do project instructions replace my custom instructions?

Only inside that project. Project instructions apply to the chats in that project and
take priority there. Everywhere else, your general custom instructions still apply.

### Can I add a chat I already started?

Yes. Drag it from the sidebar onto the project, or open the chat's **•••** menu and
choose **Move to project**. The exception is chats started with a custom GPT, which
cannot be moved into a project.

### Do Projects work on the free plan and on my phone?

OpenAI's help article lists Projects on all plans, including Free, on web and mobile.
Limits such as the number of files per project differ by plan, so check the current
article if you rely on a specific number.

## What to do next

Pick the one job you return to most often in ChatGPT and make a project for it
today. Write the instruction block above in under ten lines, add only the files you
reuse, and run one real task in it before you build a second project.
