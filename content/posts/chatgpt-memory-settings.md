---
title: "ChatGPT Memory: What It Saves and How to Control It"
description: "What ChatGPT memory keeps, where it comes from, and the settings that let you review it, delete it, or keep a chat out of it entirely."
date: 2026-12-14
slug: "chatgpt-memory-settings"
tags: ["chatgpt", "memory", "privacy", "settings"]
categories: ["AI Tools"]
draft: false
---

ChatGPT brings up a detail from weeks ago that you no longer want it to use. Or it
keeps getting your job title wrong, and you cannot find where that idea came from.
Both problems have the same root: you do not know what memory is holding or which
switch controls it.

This guide explains the parts of ChatGPT memory, where each one lives in settings,
and a simple routine for keeping it useful instead of surprising.

### Short answer

1. Memory settings are in **Settings > Personalization > Memory**.
2. **Saved memories** are details ChatGPT keeps about you. You can review, correct,
   and delete them.
3. **Reference chat history** lets ChatGPT draw on past conversations. It has a
   switch, not an item list.
4. Deleting a chat does **not** delete a saved memory taken from it.
5. Use a **Temporary Chat** when you do not want a conversation to create or update
   memories.
6. Put standing rules in custom instructions. Let memory handle facts about you.

## The parts of ChatGPT memory

Memory is not one thing. OpenAI's [help article on memory](https://help.openai.com/en/articles/8590148) describes several layers that work together. The exact
labels you see depend on your plan, region, and whether your account has the newer
memory experience.

### Saved memories

These are specific details ChatGPT keeps about you, such as your role, your
preferences, or a project you mentioned. Some are saved because you asked ("remember
that I write in British English"), and some are saved because ChatGPT judged them
useful. They are stored separately from your chats, which is why removing a chat does
not remove them.

### Reference chat history

With this on, ChatGPT can draw on your past conversations even when nothing was
saved as a memory. There is no list of what it took from them. You control it with a
switch, and OpenAI's help article says that turning it off schedules the remembered
information for deletion within 30 days. Your chats stay in the sidebar.

### Memory summary

On accounts with the improved memory experience, settings show a high-level summary
of what ChatGPT knows about you. OpenAI notes that it may leave details out, so it is
a starting point for review rather than a full record. You can correct it, and where
available you can mark a detail with **Don't mention this again**.

### Other sources

Depending on plan and region, memory can also draw on your custom instructions, files
in your Library, and connected apps such as Gmail. If ChatGPT knows something you
never typed into a chat, one of these is a likely source.

| Part | What it holds | Can you see each item? | How to remove it |
| --- | --- | --- | --- |
| Saved memories | Specific details about you | Yes | Delete the item, or ask ChatGPT to forget it |
| Reference chat history | Context drawn from past chats | No | Turn the switch off, or delete old chats |
| Memory summary | A high-level picture of you | Partly | Correct it or use "Don't mention this again" |
| Library files, connected apps | Whatever those sources contain | In their own settings | Delete the file or disconnect the app |

## Where the settings are

Open your profile menu, choose **Settings**, then **Personalization**, then
**Memory**. Depending on your account, you will see some of these controls:

- **Memory**, the main switch
- **Reference saved memories**
- **Reference chat history**
- **Memory summary**
- **Manage** or **Saved memories**, which opens the list of saved details

One dependency is easy to miss. OpenAI's help article says that turning off
**Reference saved memories** also turns off **Reference chat history**. If you only
want ChatGPT to stop using old conversations, turn off chat history and leave saved
memories alone.

## What deleting actually removes

This is where most surprises come from, because each layer is deleted separately.

- **Deleting a chat** does not delete saved memories that came from it. Delete the
  memory too.
- **Deleting a saved memory** does not delete the chat it came from. If that chat
  holds the same detail and chat history is on, ChatGPT may still pick it up.
- **Turning memory off** stops ChatGPT from using it, but it is not the same as
  deleting what is stored. Delete items if you want them gone.
- **Telling ChatGPT not to use something** in a chat changes its behavior, but
  OpenAI notes that it does not delete the source.

![Diagram showing that deleting a chat, deleting a saved memory, and turning memory off each remove only one layer](/images/posts/chatgpt-memory-delete-layers.svg "What each kind of delete actually removes")

OpenAI also says it may keep logs of deleted saved memories for up to 30 days. If you
need something fully removed, delete the saved memory, the chat, and any Library file
or connected app that holds it.

## Ask what it remembers

You do not have to dig through settings to start. OpenAI's help article says you can
ask ChatGPT what it remembers about you, and ask it to forget a saved memory in the
conversation. A prompt that gives you something you can act on:

```text
List what you remember about me, grouped as:
1. Facts about me (role, location, tools I use)
2. Preferences (tone, format, length)
3. Ongoing projects
For each item, say whether it is a saved memory or something you inferred
from past chats, if you can tell.
```

ChatGPT may not always be able to say where each item came from, so treat the source
labels as a hint. Then fix what is wrong:

```text
Forget that I work at [old company]. I now work at [new company] as [role].
```

After a request like this, check **Settings > Personalization > Memory** to confirm
the change. The settings page is the record. The chat reply is not.

## Keep a conversation out of memory

Some conversations should not shape future ones: a one-off task for someone else, a
sensitive topic, or an experiment with a different persona.

**Temporary Chat** is built for this. Temporary chats do not create or update
memories. Before your first message, you choose whether the chat uses your existing
memories, custom instructions, and plugins. Picking the unpersonalized option turns
those off, and you cannot change the choice once the chat starts. If you later save a
temporary chat, it becomes a regular chat that follows your normal settings.

If you need that separation for a whole job rather than one chat, use a project with
project-only memory instead. [How to use ChatGPT Projects to keep work
separate](/chatgpt-projects-guide/) covers when to pick that mode and how to set it.

| Situation | Best option |
| --- | --- |
| One chat you do not want remembered | Temporary Chat |
| One chat that should ignore everything ChatGPT knows about you | Temporary Chat, unpersonalized |
| Ongoing client work that must stay apart from the rest | Project with project-only memory |
| Stop ChatGPT using old chats, keep saved details | Turn off Reference chat history |
| Stop all memory use | Turn off Memory |

## Memory or custom instructions?

Both shape every answer, so it is tempting to use them for the same things. They are
better at different jobs.

OpenAI describes custom instructions as direct guidance you provide. Memory is
context that builds up across conversations. That suggests a simple split: anything
you would write as a rule goes in custom instructions, and facts that change over
time are fine in memory.

| Put it in custom instructions | Leave it to memory |
| --- | --- |
| "Answer in British English." | Your current job and team |
| "No bullet lists unless I ask." | The tools you use day to day |
| "Ask one question before long tasks." | Ongoing projects and their status |
| Topics you always want flagged | Preferences that came up in passing |

Rules in custom instructions are visible and stable. You wrote them, and you can see
all of them at once. Memory is a better place for facts that change, because it can
update as you mention new ones.

If a rule keeps getting forgotten, moving it from
memory to custom instructions is usually the fix. [How to write custom instructions
that actually change the output](/custom-instructions-that-work/) has a structure for
writing those rules.

## A five-minute monthly check

Memory drifts. Old jobs, finished projects, and one-off preferences stay around
until something removes them. A short routine keeps it accurate:

1. Open **Settings > Personalization > Memory** and read the summary or saved list.
2. Delete anything outdated, such as an old role or a finished project.
3. Correct anything half right instead of leaving it.
4. Move any rule you find in memory into custom instructions, then delete the memory.
5. Ask ChatGPT what it remembers and compare the answer with what you just kept.

If you share a device or work with confidential material, also check **Data
controls**. For personal accounts, OpenAI says chats and remembered information may
be used to improve its models while **Improve the model for everyone** is on. You can
turn that off there. See
[how to stop AI training on your chats](/stop-ai-training-on-your-chats/) for the exceptions.

If you use Claude as well, its memory has different switches and a different reset. See [how to
see, fix, or turn off Claude memory](/claude-memory-settings/).

## What to do next

Open **Settings > Personalization > Memory** now, read what is there, and delete one
item that is out of date. Then run the "List what you remember about me" prompt above
and fix anything it gets wrong.

**Next:** if you use projects, see how memory works differently in
[ChatGPT Projects vs Claude Projects](/chatgpt-projects-vs-claude-projects/).
