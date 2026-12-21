---
title: "Turn Meeting Notes into Action Items with AI: A Prompt That Holds Up"
description: "A reusable prompt and a three-step routine that turn raw meeting notes or a transcript into a checked list of owners, tasks, and due dates."
date: 2026-12-19
slug: "meeting-notes-action-items"
tags: ["meetings", "prompting", "chatgpt", "claude", "workflow"]
categories: ["Workflow"]
draft: false
---

The meeting ended an hour ago and your notes are a wall of half sentences. Somewhere
in there are four or five things people agreed to do, but nobody wrote down who owns
them or by when. Pasting the notes into ChatGPT or Claude and typing "summarize this"
gives you a tidy paragraph that sounds right and quietly drops the one task that
mattered.

The fix is not a smarter tool. It is a prompt that asks for a specific output, and a
two-minute check before you send anything.

*Checked against official docs: December 2026.*

### Short answer

1. **Paste the notes first, the instructions second.** Long input at the top, the
   request at the end.
2. **Ask for a table, not a summary:** task, owner, due date, and the line in the
   notes it came from.
3. **Forbid guessing.** If no owner or date was said, the cell says "not stated".
4. **Check every row against the source line** before you share the list.
5. **Save the prompt** so the next meeting takes thirty seconds, not ten minutes.

## Why "summarize this meeting" fails

A summary is the wrong shape for action items. A summary rewards smooth prose, so the
model merges related points, softens vague commitments into firm ones, and fills gaps
with plausible names. You end up with a list that reads well and cannot be trusted.

Three failure patterns are common:

- **Invented owners.** "Someone should check the budget" becomes "Maria will check the
  budget" because Maria spoke just before.
- **Invented dates.** "Soon" or "before the launch" turns into a calendar date.
- **Lost tasks.** A commitment buried in a side discussion disappears because it did
  not fit the summary's main thread.

Asking for structured fields, and naming what to do when a field is missing, stops
most of this. It also makes the check fast, because each row points back to a source.

## The prompt

This works in ChatGPT, Claude, and Gemini. Paste your notes or transcript between
the tags, then run it as is.

```text
<notes>
[paste meeting notes or transcript here]
</notes>

You are turning the meeting notes above into a list of action items.

Rules:
- An action item is something a person agreed to do after the meeting.
  Ideas, opinions, and open questions are not action items.
- Use only what the notes say. Do not guess owners or dates.
  If an owner or due date was not stated, write "not stated".
- For each item, copy the exact phrase from the notes that supports it.
- Keep each task under 15 words and start it with a verb.

Output:
1. A table with columns: Task | Owner | Due | Source quote
2. A short list titled "Decisions made" (decisions, not tasks).
3. A short list titled "Open questions" (raised but not resolved).
4. A list titled "Needs an owner" with every task whose owner is "not stated".
```

### Why each part is there

The structure follows the vendors' own advice. Anthropic's [prompting best
practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/use-xml-tags)
recommend putting long documents near the top of the prompt, above the instructions,
and wrapping inputs in XML tags so the model can tell your notes apart from your
request.

The same page suggests asking for relevant quotes from a document before the
model works on it, which is what the "Source quote" column does.

| Prompt part | What it prevents |
| --- | --- |
| Notes first, inside `<notes>` tags | Instructions getting mixed up with the content |
| Definition of an action item | Ideas and opinions showing up as tasks |
| "Do not guess" plus "not stated" | Invented owners and dates |
| Source quote column | Tasks you cannot trace back, and slow checking |
| Separate decisions and questions | Decisions disguised as tasks, and questions lost |
| "Needs an owner" list | Orphan tasks nobody picks up |

The "Needs an owner" list often does the most work. It turns
a vague meeting into one clear follow-up message: "These three items have no owner.
Who is taking them?"

## The three-step routine

![Five-step flow from raw meeting notes to a checked action list and follow-up message](/images/posts/meeting-notes-routine.svg "The routine: paste, run, read the gaps, check each row, send")

### Step 1: Get the raw text in one place

Use whatever you already have: typed notes, a transcript from your video call tool,
or a voice memo you transcribe. Rough is fine. Do not tidy the notes first, because
cleaning them by hand is the work you are trying to skip.

If you use the ChatGPT desktop app on a Mac, OpenAI's [ChatGPT Record help
page](https://help.openai.com/en/articles/11487532-chatgpt-record) describes a
built-in way to record a meeting and get a transcript and summary in a canvas.

At the time of writing it is limited to certain paid plans and to two hours per session, and
OpenAI says you are responsible for getting consent before recording other people.
Check that page for the current plans and limits before you rely on it.

The prompt above still works on its transcript, and gives you a stricter list than the default
summary.

### Step 2: Run the prompt and read the gaps first

Before you look at the table, read the "Needs an owner" and "Open questions" lists.
They are where the meeting actually left loose ends, and they are the reason to send a
follow-up at all.

Then scan the Owner and Due columns for "not stated". A meeting with ten tasks and
eight "not stated" dates is a meeting that needs a two-line follow-up, not a polished
recap.

### Step 3: Check each row against its quote

This is the step that makes the list safe to share. For each row, read the source
quote and ask one question: does this quote actually say that? It takes about as long
as reading the list, because the evidence sits in the same row.

Delete any row whose quote does not support it. Edit tasks that overstate a vague
promise. Only then remove the Source quote column and send the table.

## Variations for common meetings

The base prompt covers most meetings. For recurring types, change one or two lines
and save each version as its own file.

| Meeting type | Change to the prompt | Why |
| --- | --- | --- |
| Weekly team sync | Add: "Mark items that repeat from last week's list" and paste last week's table below the notes | Shows what keeps slipping |
| Client call | Add: "Separate our tasks from the client's tasks" | Two lists you send to different people |
| One-on-one | Replace the table with: "Commitments by each person, max 3 each" | Keeps it short and personal |
| Project kickoff | Add a column: "Depends on" | Surfaces blocked tasks early |

### Drafting the follow-up message

Once the table is checked, a second prompt turns it into a message you can send.

```text
Using only the checked table below, write a short follow-up message to the
meeting attendees.

- Start with one sentence on the purpose of the meeting.
- List the action items as "Owner: task (due date)".
- End with the "Needs an owner" items as a direct question.
- Plain, friendly tone. No more than 150 words.

Table:
[paste the checked table here]
```

Feed it the checked table, not the raw notes. That way the message can only contain
items you already verified.

## Keep the prompt one click away

A prompt you have to rewrite each time is a prompt you will stop using. Save the
action items prompt and the follow-up prompt as two files, using the naming and header
system in [how to build a prompt library that lasts](/prompt-library-that-gets-used/).

If you run the same meeting every week, a project is a better home. Put the prompt
in the project instructions and keep past action item tables as files, so the
assistant can compare this week with last week.

The guides on [using ChatGPT Projects
to keep work separate](/chatgpt-projects-guide/) and on [what to put in Claude
project knowledge](/claude-projects-knowledge/) show how to set that up in each tool.

### A note on confidential meetings

Meeting notes often include names, numbers, and plans that should not leave your
company. Before you paste them into a personal account, check your organization's
policy on AI tools. If your team has a business or enterprise plan, use that
workspace instead of a personal one. For ChatGPT, the [memory settings
guide](/chatgpt-memory-settings/) explains how to keep sensitive chats from shaping
future answers.

## What to do next

After your next meeting, paste the raw notes into the prompt above and read the
"Needs an owner" list before anything else. Send one message that asks who is taking
those items, then save the prompt as a file so it is ready for the meeting after that.

**Next:** to make every answer follow your preferred format without pasting rules
each time, set up [custom instructions that actually work](/custom-instructions-that-work/).
