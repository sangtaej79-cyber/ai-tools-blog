---
title: "How to Stop ChatGPT, Claude, and Gemini from Training on Your Chats"
description: "Turn off AI training in ChatGPT, Claude, and Gemini without losing your chat history, plus the thumbs-up trap and what each switch does not cover."
date: 2026-12-29
slug: "stop-ai-training-on-your-chats"
tags: ["privacy", "chatgpt", "claude", "gemini", "settings"]
categories: ["AI Tools"]
draft: false
---

You pasted a contract, a client email, or something personal into an AI chat, and now you
wonder whether it will be used to train the next model. Each tool has a switch for that, but
the names differ, the defaults differ, and none of them covers everything.

*Checked against official docs: December 2026.*

### Short answer

1. **ChatGPT:** open **Settings > Data controls** and turn off **Improve the model for everyone**.
2. **Claude:** open **Settings > Privacy** and turn off **Help improve our AI models**.
3. **Gemini:** open **Settings > Gemini History** and turn off the **Chat content** setting.
4. **Google Search:** this is a separate setting. Changing Gemini does not change it.
5. After that, avoid the thumbs up and thumbs down buttons on private chats. Feedback can
   still be used.

You keep your chat history in all three tools. You do not need to delete anything first.

## What each tool does by default

These are the rules for personal accounts, free and paid. Paying for a plan such as ChatGPT Plus
does not turn training off for you.

| | ChatGPT | Claude | Gemini |
| --- | --- | --- | --- |
| Starting point | On for Free, Plus, and Pro | Your choice, so check it | Chat content on if you are over 18 |
| Setting | Improve the model for everyone | Help improve our AI models | Chat content |
| Where | Settings > Data controls | Settings > Privacy | Settings > Gemini History |
| History stays when off? | Yes | Yes | Yes, if you change only this setting |
| Private chat mode | Temporary Chat | Incognito chat | Temporary chat |

### Work and school accounts

OpenAI says it does not train on content from Business, Enterprise, or Edu workspaces by
default. Claude's Team and Enterprise plans have separate terms, and on a work or school
Google account your administrator controls the Gemini History settings.

The risk is mixing accounts. If you do office work in a personal account, the personal
rules apply to it.

## Turn it off in ChatGPT

1. Open your profile menu and select **Settings**.
2. Select **Data controls**.
3. Turn off **Improve the model for everyone**.

The mobile steps are similar. If you use ChatGPT without signing in, there is a switch too, but
it is saved only in that browser.

OpenAI's [data controls article](https://help.openai.com/en/articles/7730893-data-controls-faq)
says turning this off does not delete or hide saved chats. New conversations still appear
in your history, and they are not used for training.

### Two places this switch may miss

- **Voice:** voice mode has its own control for sharing data for training. If you talk to
  ChatGPT, check that one as well.
- **Codex:** training on full coding environments is controlled in Codex settings. The ChatGPT
  switch does not change it.

## Turn it off in Claude

1. Click your name and open **Settings**.
2. Select **Privacy**.
3. Turn off **Help improve our AI models**.

On mobile, tap your name, then **Settings**, then **Privacy**. The setting covers coding
sessions as well as chats.

Anthropic's
[steps for this setting](https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-model-improvement-privacy-settings)
say that older stored chats are also left out of future training runs once it is off. Data
in training that has already started, or in models already trained, stays there.

### Why the choice also affects storage

With the setting on, Anthropic may keep de-identified data in its training systems for up
to five years. If you delete a chat, it is removed from Anthropic's back-end storage within 30 days.
Chats flagged for safety reasons follow different, longer rules, whatever you choose.

## Turn it off in Gemini

Gemini has two switches that are easy to confuse. One controls training. The other
controls whether your chats are saved in your history at all.

1. Go to gemini.google.com and open **Settings**, then **Gemini History**.
2. Find the **Chat content** setting, which includes text and attachments, and uncheck it.
3. Confirm by clicking **Turn off**.
4. Look at the setting for audio and Gemini Live videos and screen shares. It is off by default,
   so just confirm that it still is.

History has to be on before you can change either box.

### Do you need to turn History off too?

Usually not. Turning History off also stops future chats from being used for training, but
you lose the saved list and most connected apps. According to
[Google's Gemini History page](https://support.google.com/gemini/answer/13278892?hl=en),
chats are still kept with your account for around two months.

### Human reviewers

Google's [Gemini privacy hub](https://support.google.com/gemini/answer/13594961?hl=en) says
some chats are read by human reviewers. Reviewed chats are kept for up to three years,
even if you delete them.

Google asks you not to enter confidential information that you would not want a reviewer to
see. Take that literally, whatever your settings say.

## Check Google Search separately

If you use AI Mode or ask questions in Google Search, those belong to **Search Services History**,
not to Gemini. Until recently, stopping training there meant turning the history off.

On November 30, 2026, Google
[announced a separate training control](https://blog.google/products-and-platforms/products/search/search-services-history-controls/).
You can now keep the history and uncheck **Allow model training with your Search
Services History**. The rollout takes months, so you may not see it yet.

There is a catch with older data. Google's
[help page for this control](https://support.google.com/websearch/answer/18989250?hl=en) says
history saved while training was on can still be used unless you delete it.

## What the switches do not cover

![Diagram of what a training switch does not cover: rated replies, models already trained, copies kept for safety and service, and memory](/images/posts/ai-training-switch-gaps.svg "What a training switch does not cover")

### The thumbs-up trap

This exception is easy to miss. A rating looks like a small click, but it can send the whole
conversation with it.

- **ChatGPT:** if you rate a reply, the entire conversation may be used for training, even
  after you opt out. OpenAI says so in its
  [article on how data improves its models](https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance).
- **Claude:** a rating stores the entire related conversation for up to five years.
- **Gemini:** feedback can include the related conversations and attached content, and Google uses
  it to improve its products and machine learning.

If a reply is bad and the chat is private, type your correction in the chat instead.

### Past training cannot be undone

Turning a switch off is mostly about the future. No setting removes your words from a model
that has already been trained, so change it today rather than after the next sensitive chat.

### Not training is not the same as not storing

The companies still keep copies for a while for safety and to run the service. Memory is another
separate system: a tool can stop training on your chats and still remember facts about you. See how
to control [ChatGPT memory](/chatgpt-memory-settings/) and
[Claude memory](/claude-memory-settings/).

## Use a private chat for one sensitive topic

All three tools have a chat mode that stays out of your history and out of training. It is
the quickest choice for a single conversation.

| Tool | Name | How long a copy may be kept |
| --- | --- | --- |
| ChatGPT | Temporary Chat | Up to 30 days |
| Claude | Incognito chat | 30 days by default |
| Gemini | Temporary chat | Around two months |

Save anything you need before you close it. An incognito chat in Claude, for example, cannot be
reopened. The feedback rule still matters here, so skip the rating buttons.

## Remove the details before you paste

The safest detail is the one you never send. For most tasks, the AI does not need real
names or account numbers to help. Swap them for labels and tell the tool to keep the labels:

```text
I replaced private details with labels in square brackets, such as [CLIENT],
[PERSON 1], and [AMOUNT].

- Keep every label exactly as written.
- Do not guess what a label stands for.
- If a missing detail changes your answer, ask me about it in general terms.

Task: [what you want done]

Text:
[paste the edited text]
```

Do the replacing in your own editor first. If you ask the AI to remove the names, you have already
sent them. The same habit works for
[turning meeting notes into action items](/meeting-notes-action-items/), where names and
client details appear in almost every line.

## What to do next

Open the AI tool you use most and turn off its training setting now. Then
repeat it for every other personal account you have, because the choice never carries over
from one company to another.

**Next:** training is only half of the picture. See
[what ChatGPT memory saves and how to control it](/chatgpt-memory-settings/).
