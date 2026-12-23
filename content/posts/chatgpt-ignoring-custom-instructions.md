---
title: "Why ChatGPT Ignores Your Custom Instructions (and How to Fix It)"
description: "ChatGPT ignoring custom instructions? Run a one-line test, find out which setting or rule is getting in the way, and apply the matching fix."
date: 2026-12-23
slug: "chatgpt-ignoring-custom-instructions"
tags: ["chatgpt", "custom instructions", "troubleshooting", "settings"]
categories: ["AI Tools"]
draft: false
---

You told ChatGPT to keep answers short, skip the bullet points, or write in British
English. It did that for a while, or never did it at all. Rewriting the instructions
is the obvious move, but it only helps if the wording is the problem. Often the rule
is fine and something else is overriding it.

*Checked against official docs: December 2026.*

### Short answer

1. **Test first.** Add one rule you cannot miss, then open a new chat. This tells you
   whether your instructions are reaching ChatGPT at all.
2. **If the test fails,** check where you are: a project, an unpersonalized Temporary
   Chat, and a custom GPT each replace or skip your custom instructions.
3. **If the test passes,** look for a competing signal: a saved memory, a style
   setting, or something you typed in the chat.
4. **If nothing competes,** rewrite the rule so you can count or check it.
5. **If it only fails late in a chat,** restate the rule or start a new chat.

## Step 1: Run a one-line test

A rule like "be concise" is hard to judge, because you cannot say for sure whether it
was followed. Start with one that is impossible to miss. Add this line at the top of
your custom instructions and save:

```text
End every reply with the line: [instructions on]
```

OpenAI's [custom instructions article](https://help.openai.com/en/articles/8096356)
gives these paths at the time of writing:

- **Web and desktop:** **Settings > Personalization**, then select **ChatGPT** under
  **Custom instructions**.
- **iOS and Android:** **Settings > Customize ChatGPT**, with **Enable customization**
  switched on.

Now open a new chat outside any project and ask an ordinary question.

- **The line appears:** your instructions are loading. The problem is a conflict or
  the wording, so go to Step 3.
- **The line is missing:** they may not be reaching the chat. Go to Step 2.

Remove the test line when you are done.

### Why it has to be a new chat

The same OpenAI article says two different things about timing. One section says
updates apply immediately to all chats, including existing ones. The FAQ further down
says they show up only in future conversations. A new chat gives you a clean result
either way.

## Step 2: Check that your instructions apply here

Custom instructions feel global, but several places in ChatGPT replace them or leave
them out. These are easy to miss because nothing in the reply tells you.

| Where you are chatting | What happens to your custom instructions | What to do |
| --- | --- | --- |
| Regular chat | They apply | Go to Step 3 |
| Inside a project | Project instructions override them | Put the rule in the project's instructions |
| Temporary Chat, unpersonalized | They are turned off | Start a new one and choose the personalized option |
| Custom GPT, if you still have one | They are not used | Put the rule in your message |

### Projects

OpenAI's [projects article](https://help.openai.com/en/articles/10169521) says project
instructions apply only within that project and override your global custom
instructions. If a rule works in regular chats but not in a project, open the project,
choose **Project settings** from the menu in the corner, and add the rule there.

On Enterprise and Edu workspaces the article goes further and lists global custom
instructions as not available inside projects. The
[ChatGPT Projects guide](/chatgpt-projects-guide/) covers what to put in that box.

### Temporary Chat

Before the first message, a Temporary Chat lets you choose whether it is personalized.
According to [OpenAI's Temporary Chat page](https://help.openai.com/en/articles/8914046),
the unpersonalized option turns off memory, custom instructions, and plugins, and you
cannot change it once the conversation starts.

### Custom GPTs

OpenAI's [GPTs article](https://help.openai.com/en/articles/8554407) says GPTs do not
use saved memory or custom instructions. It also says custom GPTs are being retired,
with a standard date of December 11, 2026 and a later one for some workspaces. If you
still have access to one, your account-wide rules were never part of it.

### Still missing in a regular chat?

Open the settings page again and confirm that the text was saved in full. There is a
length limit, and it depends on your plan. At the time of writing, OpenAI lists 1,500
characters for Free and Go, and 5,000 for Plus, Pro, Business, Enterprise, and
Education. On mobile, also check that **Enable customization** is still on.

## Step 3: Look for a competing signal

If the test line shows up but one particular rule does not hold, something may be
pulling the other way. Check these three in order.

![Decision flow: run a test line, check where you are chatting if it fails, look for a conflict if it passes, then rewrite the rule or restart a long chat](/images/posts/chatgpt-ignoring-instructions-checks.svg "The order to check things in")

### What you typed in the chat

The [OpenAI Model Spec](https://model-spec.openai.com/), the document that describes
how its models should behave, says that among instructions of equal authority, a later
or more specific one usually wins. So if your settings say "under 150 words" and your
message says "explain in detail", expect a long answer.

That is the intended behavior. If you keep overriding the same rule, the rule is the
wrong default. Change it instead of fighting it.

### Style settings

The Personalization page also has a **Base style and tone** menu and separate
**Characteristics** such as warmth, emojis, and headers and lists. OpenAI says these
work alongside your custom instructions. It does not publish an order of priority, so
do not leave them pointing in opposite directions.

For example, if your instructions say "no bullet points" and
[headers and lists](https://help.openai.com/en/articles/20001038) is set to **More**,
set it to **Less** or **Default** before you touch the wording.

### Saved memories

ChatGPT may have saved a preference that you have since changed. OpenAI's
[personality article](https://help.openai.com/en/articles/11899719) says a conflicting
memory can override or reduce the style you picked. It makes sense to check for the
same clash with your written rules. This prompt gives you a starting list:

```text
List every saved memory or past preference you have about how I like
answers written: length, tone, format, language.
Then compare the list with my custom instructions and point out
anything that conflicts.
```

Treat the reply as a lead, not a record. Check the real list in settings and delete
what is out of date. [ChatGPT memory: what it saves and how to control
it](/chatgpt-memory-settings/) shows where each control is.

## Step 4: Rewrite the rule so it can be checked

If nothing is competing, the wording is the next suspect. OpenAI's
[prompting guidance](https://help.openai.com/en/articles/6654000) was written for
developers, but two of its rules fit custom instructions well: replace imprecise
descriptions with exact ones, and say what to do instead of only what not to do.

| Rule that gets skipped | Why it is weak | Rule that holds up better |
| --- | --- | --- |
| Be concise | No limit to check | Keep answers under 150 words unless I ask for more |
| Don't use jargon | Only says what to avoid | Use words a new hire would know, and define any technical term in one line |
| Be detailed but brief | Contradicts itself | Give the answer in two sentences, then offer to expand |
| Write professionally | Could mean anything | Use full sentences, no slang, no exclamation marks |

You can have ChatGPT find the weak lines for you. Paste your current text under this
prompt in a new chat:

```text
Review these custom instructions. For each line, tell me:
1. Can someone check whether it was followed by reading the reply? Yes or no.
2. Does it conflict with any other line? Name the line.
3. If it is vague or only says what to avoid, rewrite it as one
   specific, positive rule.
Do not add new rules. End with a cleaned-up version I can paste back.

[paste your instructions]
```

Then cut anything you would not miss. If you want to start again from a clean
structure, [custom instructions that actually work](/custom-instructions-that-work/)
has a four-part template.

## Step 5: Handle rules that fade in long chats

Sometimes a rule holds for the first several replies and then slips. Independent
troubleshooting guides commonly describe this pattern, and they suggest the same two
fixes: repeat the rule in your latest message, or move to a new chat.

A short reminder is enough for the first one:

```text
Before you continue, go back to my standing rules: under 150 words,
no bullet points, British English. Apply them to this reply and the rest
of this chat.
```

For the second, ask for a summary of the decisions so far, paste it into a new chat,
and carry on there. You keep the context without the long history.

## What custom instructions will not fix

Some jobs do not belong in that box, however well you word the rule:

- **Hard guarantees.** Instructions shape replies, but they do not check them. If a
  word count or a banned phrase matters, check the output yourself.
- **Facts ChatGPT does not have.** "Use our house style" does nothing until you supply
  the style guide.
- **Rules for one task.** Put those in the prompt. If you reuse the prompt, save it in
  a [prompt library you will still use](/prompt-library-that-gets-used/).

## What to do next

Add the `[instructions on]` test line to your custom instructions now, open a new chat,
and ask one question. Whether the line appears tells you to start at Step 2 or Step 3.

**Next:** once the test passes, tighten the wording with
[the four-part custom instructions structure](/custom-instructions-that-work/).
