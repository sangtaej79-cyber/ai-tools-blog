---
title: "New Claude Projects: Where Your Old Chats Went and What to Do"
description: "Claude moved your project to the new version? See what carried over, whether you can go back to classic, and which settings to check before you keep working."
date: 2026-12-26
slug: "new-claude-projects"
tags: ["claude", "projects", "settings", "troubleshooting"]
categories: ["AI Tools"]
draft: false
---

You open a Claude project you have used for months and it no longer looks like a folder
of chats. There is one main conversation, a list of threads, and something called a
Project coordinator. Before you delete anything or start again, find out which version
you have and where the original went.

*Checked against official docs: December 2026.*

### Short answer

1. **Your work should still be there.** Anthropic says instructions, files, chat history,
   and scheduled tasks come along when it moves a project.
2. **Do not delete the original project.** Its chats would disappear from the new one too.
3. **Going back depends on your plan.** Team and Enterprise users who upgraded a project
   can restore the original. For Pro, Max, and Ultra projects that Anthropic moved,
   the help pages describe no way to reverse it.
4. **Want a folder of chats for new work?** Turn off **Project coordinator** when you create a
   project, if you see that switch.
5. **Staying?** Limit how many threads run at once, because they use up your plan faster.

## What changed

In a classic project, you open separate chats that share the same files and
instructions. In the new version, the project itself is one conversation. You say what
you need, and Claude hands each piece of work to a thread that runs in the cloud.

![Two panels. Classic project: you start each chat yourself, and chats share instructions and files. New version: you write in one conversation, Claude starts threads, and threads report back](/images/posts/claude-projects-classic-vs-new.svg "Classic projects group your chats; the new version runs threads for you")

| | Classic project | New version (beta) |
| --- | --- | --- |
| How you work | You open a chat for each task | You write in one conversation and Claude starts threads |
| When you close the laptop | Your chats wait for you | Cloud threads keep working |
| Sharing with teammates | Yes, on Team and Enterprise | No, a project belongs to one user |
| Effect on your plan | Like ordinary chats | Faster, since several threads can run at once |
| Good for | Focused chats around the same files | A steady flow of related tasks |

The new version is still in beta. Anthropic's
[help article on projects](https://support.claude.com/en/articles/9517075-what-are-projects)
says it is reaching Pro, Max, and Ultra accounts in stages. On Team and Enterprise,
an owner controls whether it is on.

### Check which version you have

- **New version:** the project opens on one main conversation, with an **Overview** pane
  that lists threads.
- **Classic:** the project page lists separate chats, with the knowledge base beside them.

A new sidebar alone does not mean your project moved. Claude is also rolling out a
[new look](https://support.claude.com/en/articles/18694317-get-started-with-the-new-look-in-claude)
for the whole app. You can undo that one by clicking your name or initials in the lower
left corner and choosing **Back to the old look**. It changes the layout, not
your project's version.

## Find your old chats first

Try these places in order:

1. **The project itself.** Open the **Overview** pane with the side panel button at the
   top right, then look through the **Threads** tab. Check **Idle** and **Resolved** as
   well as the active groups.
2. **Archived projects.** On the [Projects page](https://claude.ai/projects), look for
   the archived projects tab.
3. **Your email.** If you used the project in the last 30 days, Anthropic says it emails
   you before moving it. That message can confirm what happened.

If you upgraded the project yourself, look in the new project for a file named
`UPGRADE-NOTES.md`. It lists anything the upgrade skipped.

### Why you should keep the original

An archived original looks like a duplicate, so it is tempting to tidy it away. Anthropic
warns against this: if you delete it, its chats are permanently deleted and
disappear from the new project too. Leave it archived, even if you never plan to open it.

## Can you go back to classic?

| Your situation | What you can do |
| --- | --- |
| Pro, Max, or Ultra, not moved yet | Keep working. Anthropic says other projects will move as the rollout expands |
| Pro, Max, or Ultra, already moved | No documented way to reverse it. Create a classic project for new work if you see the switch |
| Team or Enterprise, you upgraded a project | Open the archived original and click **Restore** |
| Team or Enterprise, not upgraded | Nothing to undo. Upgrading is optional, one project at a time |

Restoring does not merge anything. The new project stays, and work you did there is not
copied back. Save any finished drafts or decisions from it before you switch.

### Create a classic project for new work

1. Go to **Projects** and select **New project**.
2. Enter a name. If you see **Project coordinator**, turn it off.
3. Add your files and paste in your instructions.

Don't see the switch? Your account may only offer one kind of project for now. Anthropic's
[guide to creating projects](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)
covers the classic setup.

A rebuild is a good moment to drop stale files. The guide to
[what belongs in Claude project knowledge](/claude-projects-knowledge/) has a list of
what to keep and what to leave out.

## If you stay, change these settings first

The new version makes sense when a job keeps producing tasks, such as research for a
report or a monthly content plan. These four steps prevent the most likely surprises.

### 1. Ask before starting threads

Anthropic's
[Projects documentation](https://code.claude.com/docs/en/claude-projects) says you will
reach your limits sooner with a project than with a single session, especially on Pro.
Each running thread is a full session, and the main conversation uses your plan as well.

Paste this into the main conversation:

```text
Remember these preferences for this project:
- Answer quick questions here. Do not start a thread for them.
- Suggest threads and wait for my go-ahead before starting them.
- Run at most two threads at a time.
- Reuse an existing thread for follow-ups on the same task.
- Only post an update when something is finished or blocked.
```

Claude saves preferences like these to the project's memory. They are instructions, not
hard caps, so check now and then that it is following them.

### 2. Rewrite your project instructions

Instructions written for single chats often assume you are there to answer questions. A
thread may be working while you are away. Tell it what to do when something is missing:

```text
This project is for [one sentence on the job and who it is for].

- Use the files in this project as the source of truth.
- If a file or fact is missing, say exactly what you need and stop. Do not guess.
- Finish each task with one file and a three-line summary.
- Ask me before you send, publish, or delete anything.
```

You will find the box under **Project settings > General > Project instructions**.
Changes reach new threads, not ones already running. If yours have grown long, trim them using
[the four-part structure for custom instructions](/custom-instructions-that-work/).

### 3. Check what other projects can see

This matters if you keep a project per client. In **Project settings > General**, look at
two switches:

- **Let Claude access this project from elsewhere** is off by default, unless you
  allowed access in Claude Duet, Anthropic's assistant that works across your account. When
  it is on, Claude in your other projects can read this one.
- **Let this project and other projects message each other** is on by default. Claude
  asks before the first message to another project, but turn this off if two clients
  should never mix.

### 4. See where your usage goes

Open **Project settings > Usage** for token use by thread. If one thread dominates, pick a
smaller model or a lower effort level for new threads under **Project settings > General**.
The guide to [Claude usage limits](/claude-usage-limits/) covers the same choice for ordinary chats.

By default, a thread that hits your limit continues by itself after the reset, and that
work counts against your next window. To decide for yourself, turn off **Continue threads
automatically when usage limits reset** on the same General page.

## Which version should you use?

Choose by how the work arrives, not by which one is newer:

- **Use classic** for writing and thinking with Claude one chat at a time, for anything
  you share with teammates, and when your plan's limits are already tight.
- **Use the new version** when you hand over several related tasks and want to collect
  finished files later.
- **Use an ordinary chat** for a one-off question. Neither kind of project helps there.

If the change has you considering a different tool, compare the two in
[ChatGPT Projects vs Claude Projects](/chatgpt-projects-vs-claude-projects/).

## What to do next

Open your most important Claude project and check which version it is. If it has moved,
find one old chat you would hate to lose and copy its key decisions into a file
in the project. Then paste in the preferences block from step 1.

**Next:** decide which files deserve a place in either version with
[what to put in Claude project knowledge](/claude-projects-knowledge/).
