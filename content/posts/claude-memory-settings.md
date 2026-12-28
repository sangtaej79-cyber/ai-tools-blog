---
title: "Claude Memory: How to See, Fix, or Turn Off What It Remembers"
description: "Claude memory is on by default for personal plans. See what it saved about you, fix wrong details, and choose between pause, reset, and incognito chats."
date: 2026-12-28
slug: "claude-memory-settings"
tags: ["claude", "memory", "privacy", "settings"]
categories: ["AI Tools"]
draft: false
---

You ask Claude for a simple email and it mentions a project you finished months ago. Or it
keeps describing a job you no longer have. You never filled in a profile, so where did
that come from, and how do you make it stop?

*Checked against official docs: December 2026.*

### Short answer

1. Open **Settings > Your Claude** and select **Open** next to **Claude's memory**.
2. Read the list under **Topics**. Edit what is wrong and delete what is old.
3. To skip memory in one chat, click **+** and turn off **Memory** before your first message.
4. To leave no chat history either, use an **incognito chat** (the ghost icon).
5. To stop memory everywhere, turn off **Generate memory from chats**. Then choose **Pause**
   to keep what is saved, or **Reset** to delete it for good.
6. Deleting a chat does **not** delete the memories that came from it.

## Why Claude remembers things you never saved

Memory is on by default on Free, Pro, Max, and Ultra plans. Claude saves short notes by itself
as you chat, sorted into topics. You can also say "remember this" to save something on
purpose.

Anthropic's
[help article on memory](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context)
says it keeps everyday context such as your role, your projects, the people you work with,
and how you like things written.

### Two features that look like one

Claude has two ways to bring up the past, and each has its own switch. If you turn off
only one, the other can still surprise you.

| | Memory | Chat search |
| --- | --- | --- |
| What it uses | Saved notes about you | The text of your past chats |
| Setting name | Generate memory from chats | Search and reference chats |
| Plans | Free and paid | Paid plans |
| How you notice it | Details appear in a reply | A search step and links to old chats |
| How to remove an item | Edit or delete the topic | Delete the chat |

### What if you use Claude at work?

On Team and Enterprise plans, an owner decides whether memory is available. Many older
organizations have it off for each member until that person turns it on.

That is about to change. Anthropic says memory turns on for members who have not chosen a
setting on January 19, 2027, with some exceptions. If you want it off on a work account,
set it yourself before then.

## See and fix what is saved

1. Open **Settings > Your Claude**. In the older layout, open **Settings > Memory**.
2. Select **Open** next to **Claude's memory**.
3. Select a topic to read it.
4. Use the edit icon to correct it, or select **Delete** to remove it.

A correction applies to all conversations from then on. If your menu shows **Generate memory
from chat history** instead, you have the legacy version. Anthropic says a small number of
users still do, and the help article has a separate section for it.

### Fix it from a chat

You can also tell Claude what to change. Be specific about what to drop and what
replaces it:

```text
Update your memory about me:
- Forget: [old detail, e.g. that I work at Company A]
- Replace with: [current detail]
- Remember: [new detail that will matter next month]

Then show me the exact wording you saved.
```

The change applies from your next conversation. Open the topic list afterward to
confirm it. The list shows what is stored, while a chat reply is only Claude's description of it.

### Ask for the full list

This request adapts wording that Anthropic suggests for viewing your memory in a chat:

```text
Write out your memories of me verbatim, exactly as they appear in your memory.
After that, list separately any entry that looks outdated, contradicts another
entry, or describes a one-time task. Do not change anything yet.
```

The second part is the useful one. It turns a long list into a short set of decisions, and
you stay in charge of what gets deleted.

## Choose how much Claude should forget

Match the setting to the problem. Resetting all your memory because of one wrong job title is
rarely worth it.

![Decision chart. One wrong detail: edit or delete the topic. One chat: turn memory off in the plus menu. No saved history: incognito chat. Stop for now: pause memory. Start over: reset memory](/images/posts/claude-memory-choices.svg "Pick the smallest step that solves your problem")

| Option | Uses your saved memory? | Adds new memories? | Stays in chat history? |
| --- | --- | --- | --- |
| Normal chat | Yes | Yes | Yes |
| Chat with Memory off | No | No | Yes |
| Incognito chat | No | No | No |
| Memory paused | No | No | Yes |

### Turn memory off for one chat

Start a new chat, click **+** in the message box, and click **Memory** to turn it off. On
mobile, tap **+**, and then **More** if you do not see the switch. Do this before the first
message, because the setting locks once the chat starts.

This suits a favor for a friend or a test with a made-up scenario. The chat stays in
your history, and Claude can still find it later when it searches past chats.

### Use an incognito chat

Click the ghost icon at the upper right of a new chat. The conversation is not saved to
your history or to memory. Three limits are easy to miss, according to the
[incognito help page](https://support.claude.com/en/articles/12260368-use-incognito-chats):

- You cannot reopen it after closing, so copy anything you need first.
- It is still kept for 30 days by default, and work accounts may keep it longer.
- It can still see your personal preferences, so it is not a blank slate.

Incognito is not available inside projects. Turn off **Memory** in the **+** menu there instead.

### Pause or reset everything

Turning off **Generate memory from chats** gives you two choices:

- **Pause memory** keeps your saved notes but stops using them and adding to them. Chats you have
  while paused are not added later.
- **Reset memory** permanently deletes everything, including project memories. You cannot undo it.

If you are unsure, pause first. A week without memory shows you whether you miss it.

Save a copy before you turn anything off, because the export option is hidden while memory is
off. On the web or desktop app, select **Export** next to **Export memory** in
**Settings > Your Claude**.

## What deleting does not remove

Most confusion starts here, because chats and memories are stored separately.

- **You delete a chat:** memories that came from it stay. Delete the topic as well.
- **You delete a memory:** the original chat stays, and chat search can still find it on paid
  plans.
- **You reset memory:** chats where Claude already used a memory still contain that text.

To remove a sensitive detail properly, do it in this order:

1. Delete the detail from the topic list.
2. Delete the chat where you first mentioned it.
3. Delete any later chat where Claude repeated it.

### What about health or other private topics?

Claude does not store sensitive subjects such as health, religion, or politics by
default. That changes only if you turn on **Include sensitive topics in memory**.

Anthropic also lists details that are never saved, even if you ask, including government
ID numbers and financial account numbers. They can still sit in the chat itself, so avoid pasting
them in the first place.

## Keep projects separate

Each project has its own memory. By default the traffic runs both ways: Claude also uses your general
memory inside the project, and can refer to project memories in chats outside it. It does not use one
project's memory in another project.

If you do client work, turn off **Use account memory** under **Memory** on that project's page. Then
put the facts the project needs in its files, where you control the wording. The guide to
[what to put in Claude project knowledge](/claude-projects-knowledge/) covers what belongs there.

## Memory, or instructions?

Memory is good for facts that change. It is a weak place for rules, because Claude decides what to save
and how to phrase it.

| What you want Claude to know | Best place |
| --- | --- |
| "I moved to the finance team in November" | Memory |
| "Never use bullet points in emails" | Account instructions |
| "This client uses British spelling" | Project instructions |
| "Ignore my usual style for this one" | The chat itself |

If you find a rule in your topic list, move it to your instructions and delete the
memory. The [four-part structure for custom instructions](/custom-instructions-that-work/)
helps you write it so that it holds.

## What to do next

Open **Settings > Your Claude**, open **Claude's memory**, and read every topic once. Delete
one entry that is out of date and correct one that is half right. Then put a reminder in your
calendar to do it again in a month.

**Next:** if you also use ChatGPT, its layers and delete rules are different. See
[what ChatGPT memory saves and how to control it](/chatgpt-memory-settings/).
