---
title: "Custom GPT Not Found? How to Rebuild It After the Retirement"
description: "Custom GPTs were retired on December 11, 2026. See what you can still get back, how to recover lost instructions, and how to rebuild yours as a project."
date: 2026-12-30
slug: "custom-gpt-not-found"
tags: ["chatgpt", "custom gpts", "projects", "troubleshooting"]
categories: ["AI Tools"]
draft: false
---

You open the custom GPT you use every week and the link leads to an error page, or the GPT is
missing from your sidebar. Nothing is wrong with your account. OpenAI retired custom GPTs on
December 11, 2026, and on a personal plan the practical way forward is to rebuild yours.

*Checked against official docs: December 2026.*

### Short answer

1. **Do not look for a restore button.** The GPT itself no longer runs on personal plans.
2. **Open an old chat with it.** Past conversations stay in your chat history, and they show
   how the GPT behaved.
3. **Find your instructions and files.** If the instructions are lost, use the recovery
   prompt below to draft new ones from old answers.
4. **Rebuild it as a ChatGPT project.** Projects hold instructions and files, and they exist on
   the Free plan too.
5. **On a work account, ask your admin first.** Some workspaces have until February 28, 2027.

## What stopped, and what is still there

OpenAI's [GPTs article](https://help.openai.com/en/articles/8554407-gpts-in-chatgpt) gives
December 11, 2026 as the standard retirement date. Workspaces with an approved deferral, and
FedRAMP workspaces (a US government security standard), have February 28, 2027 instead.

| Part of your GPT | Now | What to do |
| --- | --- | --- |
| The GPT and its link | Closed, unless it was migrated or deferred | Rebuild it |
| Old chats with it | Still in your history | Use them as examples |
| Instructions | Gone from view if you kept no copy | Recover or rewrite them |
| Knowledge files | Do not count on getting them back | Upload your own originals |
| Custom actions | Never transferred, even with migration | Look for an app that does the job |

If you migrated before the deadline, look under **Plugins** in the sidebar. A migrated GPT
becomes a private plugin, so anyone you shared the old one with needs access again.

### Can OpenAI restore it?

Do not plan on it. In a
[December thread on OpenAI's forum](https://community.openai.com/t/migrate-to-plugin-button-never-appeared-lost-access-to-all-my-custom-gpt-instructions-after-december-11/1439560),
a Plus user said the migration button never appeared and 12 GPTs were lost. OpenAI's support
account replied that a team was looking into recovery options, but had not confirmed any.

If a GPT mattered to your business, open a support request and include the old GPT links. Then
start rebuilding anyway, because the request may lead nowhere.

A data export is also uncertain. OpenAI's
[export article](https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data)
promises chat history and other account data. It does not mention GPT instructions or files.

## Pick the right replacement

![Five situations and where to go: you have the instructions, build a project; you lost them, recover from old chats; it is a work account, ask your admin; it used custom actions, check the plugin directory; someone else made it, ask the creator](/images/posts/custom-gpt-replacement-paths.svg "Start from your situation, not from the tool")

OpenAI's named replacement is plugins, but that does not suit everyone. Its
[plugins article](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) says personal
skills, the plugin part that holds reusable instructions, are generally available to Business,
Enterprise, Healthcare, and Edu users. Free, Go, Plus, and Pro are not on that list.

| Replacement | Good for | Watch out for |
| --- | --- | --- |
| ChatGPT project | Personal plans, instructions plus files | It is a workspace, not a public link |
| ChatGPT skill or plugin | Business, Enterprise, and Edu teams | Admin settings can block it |
| Claude skill | A method you repeat across many tasks | Different tool, some setup |

For a GPT that was mainly instructions and a few files, start with a project.

## Recover lost instructions from old chats

Search your chat history for conversations with the GPT. Choose three answers you were happy with
and copy each one together with the message that produced it. Then open a new regular chat and
paste this:

```text
I had a custom assistant that no longer exists. I lost its instructions.
Below are three real exchanges with it.

Write a new instruction set that would produce answers like these.

Rules:
- Only include a rule if you can see evidence for it in the examples.
- After each rule, name the example that shows it (1, 2, or 3).
- Cover: role, audience, structure, length, tone, and things it avoided.
- List separately what you cannot tell from the examples.
- Keep the instructions under 300 words.

EXAMPLE 1
My message: [paste]
Its answer: [paste]

EXAMPLE 2
My message: [paste]
Its answer: [paste]

EXAMPLE 3
My message: [paste]
Its answer: [paste]
```

The result is a reconstruction, not your original text. Read the "cannot tell" list closely,
because that is where your forgotten rules are. Add those by hand, then delete the example numbers.

If the draft is vague, tighten it with the four-part structure in
[custom instructions that actually work](/custom-instructions-that-work/).

## Rebuild it as a ChatGPT project

These steps follow OpenAI's
[projects article](https://help.openai.com/en/articles/10169521-projects-in-chatgpt).

1. On the web, hover over **Projects** in the sidebar and select the plus icon. In the mobile app,
   select the plus icon.
2. Enter a name and select **Create project**.
3. Open the **•••** menu in the upper-right corner and select **Project settings**.
4. Paste your instructions into the **Instructions** field.
5. Upload your original files to the project.
6. Start a new chat inside the project and run a task the old GPT handled well.

At the time of writing, a project holds 5 files on Free, 25 on Go and Plus, and 40 on Pro,
Business, Enterprise, and Edu. If you had many small files, merge related ones first.

Old GPT chats cannot be moved into the project. Leave them in your history, or copy one or two
good answers into a document and upload it as an example.

### Change the memory setting to match your old GPT

This is easy to miss. OpenAI says GPTs did not use your saved memory, custom instructions, or
earlier conversations. Every chat started fresh.

A project on **Default memory** can draw on more than that, so the same instructions may give
different answers. To get closer to the old behavior, open **Project settings**, find **Memory**,
choose **Project-only memory**, and select **Save**.

It is not an exact match, because chats inside the project can still inform each other. The
[ChatGPT Projects guide](/chatgpt-projects-guide/) covers the memory modes in more detail.

### Bring back your conversation starters

Conversation starters generally do not carry over, and a project does not need them. Keep them as a
short list in the instructions:

```text
When I type one of these words alone, do the matching task:
- "brief": ask me for the topic, audience, and deadline, then draft a one-page brief.
- "check": review the text I paste next against the style guide file.
- "short": rewrite your last answer in under 100 words.
```

## If other people used your GPT

Select **Share** in the project to invite people with chat or edit access. Give edit access only to
people who should be able to change the instructions.

A shared project is not the same as a public GPT. The number of collaborators is limited by plan:
5 on Free, 10 on Go and Plus, and 100 on Pro at the time of writing. It also always uses project-only
memory.

If strangers used your GPT through a public link, a project will not replace that. Publish the
instructions as a prompt that people can paste into their own project.

## If your GPT used custom actions

Custom actions connected a GPT to an outside service. According to OpenAI's
[retirement FAQ](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq),
they do not transfer. Someone has to rebuild them with a supported connector or a custom MCP server,
which is developer work.

Before paying for that, open **Plugins** in the sidebar and check whether an existing plugin already
connects to the service. What you can install depends on your plan and workspace.

## If someone else made the GPT

You cannot migrate a GPT you only used. OpenAI's FAQ also says that access to a public GPT does not
guarantee access to its replacement. Ask the creator whether a new version exists.

If you cannot reach them, use the recovery prompt on your own old chats. Treat the result as your
own version, and do not republish someone's work under your name.

## Should you move to Claude instead?

It is worth considering if you already use Claude. Anthropic's
[skills article](https://support.claude.com/en/articles/12512180-use-skills-in-claude) lists skills
on every plan, including Free, as long as code execution is turned on.

A skill suits a method, such as "review a contract my way", because Claude can apply it in any
chat where it is relevant. A project suits one ongoing job with its own files. For a side-by-side
look at the project option, see
[ChatGPT Projects vs Claude Projects](/chatgpt-projects-vs-claude-projects/).

## Test it before you rely on it

Take three old messages you sent the GPT and run each in a new chat in the project. Compare the new
answers with the old ones.

| What you see | Likely cause | Fix |
| --- | --- | --- |
| Right facts, wrong format | The format rule was lost | Add a countable rule, such as "five bullets" |
| Generic answers | A knowledge file is missing | Upload the original and name it in the instructions |
| Details from other work appear | Default memory | Switch to project-only memory |

Do not expect identical wording. The model may differ from the one your GPT used, so
judge whether the answer is usable, not whether it matches.

## What to do next

Pick the one GPT you miss most, open your best old chat with it, and run the recovery prompt or
paste your saved instructions into a new project. Then save those instructions in a plain text file
outside ChatGPT, so the next retired feature costs you minutes.

**Next:** keep that file useful with
[a prompt library that lasts](/prompt-library-that-gets-used/).
