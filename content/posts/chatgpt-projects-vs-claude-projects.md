---
title: "ChatGPT Projects vs Claude Projects: Which to Use for Ongoing Work"
description: "Compare ChatGPT Projects and Claude Projects on files, instructions, memory, and sharing, and pick the one that fits the ongoing job you need it for."
date: 2026-12-18
slug: "chatgpt-projects-vs-claude-projects"
tags: ["chatgpt", "claude", "projects", "comparison"]
categories: ["AI Tools"]
draft: false
---

You have a job that keeps coming back: a client newsletter, a research report, a
course you are building. Both ChatGPT and Claude offer a "Projects" feature for
exactly this, and on paper they sound the same.

In practice they differ in how they
carry context between chats, how much material they can hold, and who you can share
them with. Those differences decide which one fits your work.

*Checked against official docs: December 2026.*

### Short answer

1. **Both work for solo, ongoing jobs** and both are available on free plans, with
   limits.
2. **Pick ChatGPT Projects** if you need to share the project with people outside a
   company workspace, or want to move existing chats in.
3. **Pick Claude Projects** if the job runs on a large pile of reference material
   and you are on a paid plan, where the knowledge base scales up on its own.
4. **For confidential client work**, both can keep a project's memory apart from the
   rest of your account. You have to switch that on deliberately in each tool.
5. **On a team plan**, either works. Claude shares only within your organization.

## What both features have in common

The basic idea is the same in both tools. A project is a workspace for one ongoing
job, with its own chats, its own uploaded files, and its own instructions.

- **Instructions** apply to every chat in the project, so you stop pasting the same
  background into each new conversation.
- **Files** you upload once are available in every chat in the project.
- **Chats** stay grouped, so you can find the work again.

If you have not used either yet, the setup guides for
[ChatGPT Projects](/chatgpt-projects-guide/) and
[what to put in Claude project knowledge](/claude-projects-knowledge/) cover the
first steps. This post is about choosing between them.

## Side-by-side comparison

Plan details change often, so the table sticks to how each feature works rather than
exact file counts or prices.

| | ChatGPT Projects | Claude Projects (classic) |
| --- | --- | --- |
| Free plan | Yes, with fewer files per project | Yes, up to five projects |
| Instructions | Project instructions override your global custom instructions | Project instructions apply to every chat in the project |
| Files | A per-project file limit that depends on your plan | A knowledge base; on paid plans it switches to retrieval when it gets large |
| Context between chats | Default memory can draw on other chats in the same project | Not shared unless it is in the knowledge base, or brought in by memory or chat search |
| Keeping memory separate | "Project-only" memory setting | Turn off "Use account memory" on the project page |
| Sharing | All plans, including Free | Team and Enterprise only, within the organization |
| Move existing chats in | Yes, except custom GPT and temporary chats | Not described in Anthropic's help pages |

Sources: OpenAI's ["Projects in ChatGPT"](https://help.openai.com/en/articles/10169521)
and Anthropic's ["What are projects?"](https://support.claude.com/en/articles/9517075-what-are-projects),
["How can I create and manage projects?"](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)
and [chat search and memory](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context)
articles.

## Where they really differ

### How context carries from one chat to the next

This is the difference you will feel most often.

In ChatGPT, a project uses either **default memory** or **project-only memory**. With
default memory, your saved memories are used and chats can draw on other
conversations in the same project.

With project-only memory, your saved memories are
not used and chats cannot reference conversations outside the project. You can pick
the setting when you create the project and change it later, except in shared
projects, which always use project-only memory.

In a classic Claude project, Anthropic says context is not shared across chats unless
you add it to the knowledge base.

Memory adds a layer on top of that: each project has
its own memory, which Claude uses alongside your memory from chats outside projects,
but not memory from other projects. On paid plans, Claude can also search past chats,
and inside a project that search stays within the project.

![Side-by-side diagram of what a new chat can see in ChatGPT Projects and in classic Claude Projects](/images/posts/projects-context-chatgpt-vs-claude.svg "How context reaches a new chat in each tool")

The practical result: in Claude, anything that must survive across chats belongs in
the knowledge base or the instructions. A short overview file with decisions and
current status, as described in
[the Claude project knowledge guide](/claude-projects-knowledge/), does that job.

### How much reference material you can load

ChatGPT sets a maximum number of files per project, and the limit depends on your
plan. Check the help article above for the current numbers. File limits are separate from
[the shared usage allowance on ChatGPT Plus](/chatgpt-usage-limits/), which covers higher
reasoning, images, and Voice.

Claude's knowledge base works differently on paid plans. When project knowledge gets
close to the context limit, Claude switches to retrieval (RAG, short for retrieval
augmented generation: it searches your files and pulls in the relevant parts instead
of reading everything). Anthropic says this can expand a project's capacity by up to
ten times.

If your job leans on long manuals, transcripts, or a large codebase,
this matters more than any other row in the table.

### Sharing with other people

ChatGPT lets you share projects on every plan, including Free, across web and mobile.
You invite people with chat or edit access, and the number of collaborators depends
on your plan.

Claude limits sharing to Team and Enterprise plans, and only with members of your
organization, with "Can view" or "Can edit" permissions. If you work with a freelance
client who uses a different account, ChatGPT is the simpler choice.

### Keeping client work separate

Both tools can stop one job's details from showing up in another, but neither does it
by default for personal accounts.

- **ChatGPT:** choose project-only memory in the project's settings. More on how
  memory works in [how to control ChatGPT memory](/chatgpt-memory-settings/).
- **Claude:** on the project's page, under **Memory**, turn off **Use account
  memory** to keep the project's memory fully separate.

If separation is a legal or contractual requirement, do not rely on a memory switch
alone. Check your plan's data controls and your organization's rules too.

## Claude's new version of projects

Anthropic is rolling out a new version of projects in beta, in stages, on Pro, Max,
and Ultra plans, and on Team and Enterprise plans where an owner turns it on. In the
new version, a project is one conversation: you say what you need and Claude splits
the work into parallel threads that run in the cloud.

Two points matter for this comparison. Projects on the new version cannot be shared
with other members. And existing projects are being moved over for some users, with
instructions, files, and chat history kept. If your Claude project page looks
different from the description above, see
[where your old chats went and what to do](/new-claude-projects/).

## Which one to use

Match the tool to the job rather than to habit.

| Your situation | Better fit | Why |
| --- | --- | --- |
| Solo writing job with a style guide and a few examples | Either | Both handle a small set of files and short instructions well |
| Large reference library (manuals, transcripts, code) | Claude, paid plan | Knowledge base scales with retrieval |
| Sharing with someone outside your company | ChatGPT | Sharing works on all plans, by invite or link |
| Team inside one company workspace | Either | Both support shared projects on business plans |
| You already have useful chats scattered around | ChatGPT | Existing chats can be moved into a project |
| Strict separation between clients | Either, set up correctly | Both have a switch to isolate project memory |

If you already pay for one tool, start there. The habits that make a project useful
are the same in both: one project per job, short instructions, and only files you
will reuse. Those habits carry over if you switch later.

A starter instruction block that works in either tool:

```text
This project: [one sentence on the job and who it is for]
Audience: [who reads the output and what they already know]
Always:
- [format or length rule]
- Use the files in this project as the source of truth.
Never:
- [the mistake you keep correcting]
- Guess a fact that is not in the files. Say it is missing instead.
```

For the wording of each rule, the approach in
[how to write custom instructions that actually change the output](/custom-instructions-that-work/)
applies here too.

## What to do next

Write down your one ongoing job and check it against the "Which one to use" table.
Then create a single project in the tool that fits, set its memory to stay separate
if the work is for a client, and paste in the instruction block above.

**Next:** for a first task to run in your new project, try the prompt in
[turn meeting notes into action items](/meeting-notes-action-items/).
