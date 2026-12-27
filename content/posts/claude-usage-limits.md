---
title: "Claude Usage Limit Reached? What It Means and How to Make It Last"
description: "Claude usage limit reached? Find out which limit you hit, when it resets, and which model, effort, and chat habits make your weekly allowance last longer."
date: 2026-12-27
slug: "claude-usage-limits"
tags: ["claude", "usage limits", "settings", "troubleshooting"]
categories: ["AI Tools"]
draft: false
---

You are halfway through a task and Claude tells you that you have reached your limit.
The message does not explain why today ran out faster than yesterday, or whether waiting
a few hours will help. That depends on which limit you hit, so check that first.

*Checked against official docs: December 2026.*

### Short answer

1. Open **Settings > Usage**. See whether **Current session** or **Weekly limits** is full.
2. **Session full:** it resets five hours after your first message in that session.
3. **Weekly full:** wait for the reset time shown there, or pay for more usage.
4. Click the model name next to the send button. Use **Sonnet** at **Low** or **Medium**
   effort for routine work.
5. Start a new chat for each new topic. Long chats use more of your limit.
6. Keep files you reuse in a project instead of uploading them again.

## Which limit did you hit?

Claude can stop you for different reasons, and they have different fixes. Anthropic's
[article on usage and length limits](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work)
describes them this way:

| Limit | What it covers | When it clears | What helps |
| --- | --- | --- | --- |
| Session | Everything you do in a five-hour period | Five hours after your first message | Wait, then spread heavy work out |
| Weekly | Your total use across all models | A fixed day and time set for your account | Cheaper settings, or paid credits |
| Weekly, Fable only | Fable models, on plans that include them | Once a week | Switch to another model |
| Length | The size of one chat | It does not reset | Start a new chat |

![Decision chart. Session limit full: wait for the five-hour reset. Weekly limit full: wait for the weekly reset or use credits. One chat too long: start a new chat](/images/posts/claude-which-limit.svg "Match the fix to the limit you hit")

### Two details that surprise people

**All your Claude apps share one allowance.** Chats on the web, the desktop app, Claude Code, and
Claude Duet all count toward the same limits. A long coding session in the morning leaves
less for writing in the afternoon.

**The five-hour reset does not refill the week.** If you come back after the session
reset and are still blocked, look at the weekly bar. Its reset time stays the same no
matter when you start working.

## Why it runs out at different speeds

There is no fixed number of messages to count. Anthropic lists message length,
attachments, conversation length, tools, model, and effort level among the things that
affect your usage. Two people can send the same number of messages and end the
day with very different bars.

### The holiday offer may change what you see

From December 21, 2026 to January 3, 2027 at 4pm PT, usage counts half as much toward
the limits on eligible paid plans, according to Anthropic's
[holiday promotion page](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion).
Free plans are not included.

When it ends, the same work will fill the bar about twice as fast as it did during the offer.
If Claude seems to run out early in January, compare it with a normal week,
not with the holidays.

## Fix 1: Lower the effort level

Effort controls how much thinking Claude applies to a response. Higher effort takes
longer, uses more tokens (the small chunks of text Claude processes), and brings you to
your limit sooner.

1. Click the model name next to the send button.
2. Click **Effort**.
3. Choose a level. The recommended one is marked **Default**.

On mobile, tap the model name in the message box, then **Effort**. You can change it at
any point in a chat, and it applies from the next response.

Older guides tell you to turn thinking off to save usage. That does not work on Opus 5.6 or
Sonnet 5.6, because thinking is always on. Anthropic's
[guide to model and effort settings](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings)
says to choose a lower effort level instead.

## Fix 2: Match the model to the job

Anthropic positions Sonnet for everyday work and Opus for the most demanding tasks. Its
[Claude Code usage guide](https://support.claude.com/en/articles/14552983-models-usage-and-limits-in-claude-code)
says Opus uses meaningfully more of your quota and suggests Sonnet for routine
work. The same thinking applies to your chats.

These starting points are suggestions, not official rules:

| Job | Start with | Move up when |
| --- | --- | --- |
| Rewrite, short summary, simple question | Sonnet, Low | It misses an instruction you stated clearly |
| Email, outline, comparing options | Sonnet, Medium | The reasoning skips a trade-off you can name |
| Long document analysis, detailed plan | Opus, its default level | You can point to a specific gap in the answer |
| Hard problem where a mistake is costly | Opus, High or above | Split the task first, then decide |

Change one thing at a time. If a better prompt fixes the answer, you do not need the
bigger model.

**On Pro, watch for Fable.** Fable models are not part of the Pro allowance. They run on
paid credits from the start. Max and Ultra include Fable for up to half of the weekly
limit, and it uses that limit faster than other models.

## Fix 3: Stop dragging long chats along

A long chat carries its history with it. When it gets close to the maximum size, Claude
can summarize the earlier messages so you can continue, and Anthropic says that this
uses more of your limit too.

Start a new chat when the topic changes. If you need to continue the same work, ask for a
handoff note first:

```text
I am moving this work to a new chat. Write a handoff note I can paste there.

Include only:
- The goal, in one sentence
- Decisions we made, with the reason for each
- The latest version of anything we wrote, in full
- Open questions and the next step

Leave out ideas we rejected. Do not add anything new.
```

Read the note before you leave. If a decision is missing, it is easier to fix while the
old chat is still open.

## Fix 4: Ask once, with everything included

Every follow-up is another message. Anthropic's
[best practices](https://support.claude.com/en/articles/9797557-usage-limit-best-practices)
recommend grouping related questions and giving the background at the start. This
template does both:

```text
Task: [what you want, in one sentence]
Background: [who it is for and why]
Source: [paste the text, or name the attached file]

Do all of these in one reply:
1. [first item]
2. [second item]
3. [third item]

Format: [table, list, or paragraphs], under [number] words.
If something essential is missing, ask me all your questions at once
before you start.
```

If you send the same kind of request every week, save the finished version in a
[prompt library](/prompt-library-that-gets-used/) so you do not rebuild it by trial and
error.

## Fix 5: Reuse files and switch off extras

### Put repeat files in a project

Project files are cached, which means Claude keeps a processed copy for a while. When you use them
again during that time, the cached part counts less against your limits. After a long break, the
first message counts the content in full again, so do related work in one sitting.

Keep only the files you need. The guide to
[Claude project knowledge](/claude-projects-knowledge/) explains what to leave out.

### Turn off tools you are not using

Anthropic describes tools and connectors as token-intensive. Turn off connected apps that a chat
does not need, and tell Claude not to search the web when your answer is already in the
file. Save Research for questions that need many sources.

### Check whether your project runs threads

The newer version of Claude Projects can run several threads at once, and each one uses your
plan. If your limit started disappearing after your project changed, see
[how to limit threads in the new Claude Projects](/new-claude-projects/).

## If you are blocked right now

Go through these in order, cheapest first:

1. **Look for a reset.** Anthropic sometimes gives eligible plans a
   [limit reset](https://support.claude.com/en/articles/17007452-what-is-a-limit-reset).
   If you have one, **Settings > Usage** shows a **Reset for free** button. You cannot undo it,
   so save it for a deadline if the expiry date allows.
2. **Wait, if it is the session limit.** The time left is on the same page.
3. **Use credits for a rare busy week.** Pro, Max, and Ultra users can turn on
   [usage credits](https://support.claude.com/en/articles/12429409-manage-usage-credits-for-paid-claude-plans)
   and keep working at standard API rates, on top of the subscription.
4. **Upgrade if it happens most weeks.** The new plan's limits apply right away. Try
   the fixes above for one full week first.

### Before you turn on credits

- Set a monthly spend limit with **Adjust limit**. Do not leave it on unlimited.
- Leave auto-reload off until you know what a normal week costs.
- Check the expiry date before you pay. Credits bought since December 7, 2026 generally
  expire after 12 months, and purchases are generally non-refundable.
- Remember that work continues on credits without stopping once they are on.

## What to do next

Open **Settings > Usage** now and note how full both bars are and when your week resets.
Then set your next routine chat to Sonnet at Low or Medium effort. Check the page again in
a week, and compare before you pay for anything.

**Next:** if you also use ChatGPT, its limits work differently. See
[what uses up a ChatGPT Plus limit](/chatgpt-usage-limits/).
