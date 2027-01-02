# Topic log and fallback ideas

Topics are not decided in advance (owner's rule, 2026-12-24). Each scheduled run
researches the latest changes and reader questions right before writing, then picks
one topic. This file records what was chosen and keeps spare ideas.

## How a run picks its topic
1. Read about the last 30 days of official changes:
   [OpenAI](https://openai.com/products/release-notes/),
   [Claude](https://claude.com/changelog),
   [Gemini](https://gemini.google/release-notes/). Check the newest entry's date,
   because fetched copies can be months old.
2. Search for what people are asking now: how-to questions, fixes, comparisons.
3. List 3-5 candidates. Each must be a practical guide (not a news roundup), answer one
   query no existing post covers, be supported by official pages, and still be useful
   in about 6 months.
4. Keep Gemini-focused posts the smallest share (owner's rule, 2026-12-24). Count posts
   by main focus: ChatGPT, Claude, Gemini, tool-neutral (including comparisons). A Gemini
   topic is allowed only if the Gemini count stays lower than each of the other three
   after adding it, and only if it is clearly stronger than every other candidate.
5. Pick the strongest current reader need. If candidates are close, prefer whichever of
   ChatGPT, Claude or tool-neutral has the fewest posts.
6. If nothing passes, use the most relevant `todo` row below that passes step 4.

Log the choice here in the same commit as the post: add a row, or update the existing
one, with `published YYYY-MM-DD (why now: <reason, source URL>; for: <who> -> <takeaway>)`. `todo` rows are ideas,
not an order. If an idea is outdated or unsupportable, mark it `skipped: <reason>`.
Every post follows "Latest state only" in docs/POST-QUALITY-CHECKLIST.md.

## Log and ideas

| # | Title (working) | Slug | Keyword | Category | Status |
|---|---|---|---|---|---|
| 1 | How to Use ChatGPT Projects to Keep Work Separate | chatgpt-projects-guide | chatgpt projects | AI Tools | published 2026-12-11 |
| 2 | Claude Projects: What to Put in Project Knowledge | claude-projects-knowledge | claude projects | AI Tools | published 2026-12-11 |
| 3 | ChatGPT Memory: What It Saves and How to Control It | chatgpt-memory-settings | chatgpt memory | AI Tools | published 2026-12-14 |
| 4 | ChatGPT Projects vs Claude Projects: Which to Use for Ongoing Work | chatgpt-projects-vs-claude-projects | chatgpt projects vs claude projects | AI Tools | published 2026-12-18 |
| 5 | Turn Meeting Notes into Action Items with AI | meeting-notes-action-items | ai meeting notes | Workflow | published 2026-12-19 |
| 6 | Why ChatGPT Ignores Your Custom Instructions (and How to Fix It) | chatgpt-ignoring-custom-instructions | chatgpt ignoring custom instructions | AI Tools | published 2026-12-23 |
| 7 | ChatGPT vs Claude vs Gemini for Long Documents | chatgpt-claude-gemini-long-documents | best ai long documents | AI Tools | todo |
| 8 | Gemini Gems Are Now Skills: How to Find and Rebuild Yours | gemini-gems-to-skills | gemini gems to skills | AI Tools | todo (low priority: Gemini limit) |
| 9 | A Prompt Template for Summarizing Long PDFs | summarize-long-pdf-prompt | summarize pdf ai | AI Tools | todo |
| 10 | How to Export Your ChatGPT Chat History and Data | export-chatgpt-chat-history | export chatgpt chat history | AI Tools | todo |
| 11 | How to Delete Your Gemini History and Control What Google Keeps | delete-gemini-history | delete gemini history | AI Tools | todo (low priority: Gemini limit) |
| 12 | How to Stop AI from Making Things Up | reduce-ai-hallucinations | ai hallucinations | AI Tools | todo |
| 13 | Claude Usage Limit Reached? What It Means and How to Make It Last | claude-usage-limits | claude usage limit reached | AI Tools | published 2026-12-27 (why now: Opus 5.6 and Sonnet 5.6 arrived December 21 with thinking always on, so effort level is now the main way to save usage, and usage counts half until January 3, https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion) |
| 14 | How to Schedule Recurring Prompts in Gemini | gemini-scheduled-prompts | gemini scheduled actions | AI Tools | todo (low priority: Gemini limit) |
| 15 | Use AI to Clean Up Messy Spreadsheet Data | ai-clean-spreadsheet-data | clean data with ai | Workflow | todo |
| 16 | How to Share a ChatGPT Conversation (and Stop Sharing It) | share-chatgpt-conversation | share chatgpt chat | AI Tools | todo |
| 17 | What Not to Paste into ChatGPT: A Privacy Checklist | ai-privacy-checklist | chatgpt privacy | AI Tools | todo |
| 18 | Write Better Emails Faster with a Reusable Prompt | ai-email-prompt-template | ai email prompt | Workflow | todo |
| 19 | Research a Topic with AI Without Losing Sources | ai-research-with-sources | ai research sources | Workflow | todo |
| 20 | A Weekly Review Routine Using an AI Assistant | ai-weekly-review-routine | ai weekly review | Workflow | todo |
| 21 | Get Useful Feedback on Your Writing from AI | ai-writing-feedback-prompt | ai writing feedback | Workflow | todo |
| 22 | Turn a Rough Outline into a First Draft with AI | outline-to-draft-ai | ai first draft | Workflow | todo |
| 23 | ChatGPT Plus Limit Running Out Fast? What Uses It and How to Fix It | chatgpt-usage-limits | chatgpt plus usage limit | AI Tools | published 2026-12-25 (why now: Plus, Pro and Business moved to one shared usage allowance in December and ChatGPT can now switch to higher reasoning by itself, https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits) |
| 24 | New Claude Projects: Where Your Old Chats Went and What to Do | new-claude-projects | new claude projects | AI Tools | published 2026-12-26 (why now: Anthropic is moving existing Pro, Max and Ultra projects to a new threaded version in stages, Team organizations started getting it by default on December 17, and users are asking how to go back, https://support.claude.com/en/articles/9517075-what-are-projects) |
| 25 | Claude Memory: How to See, Fix, or Turn Off What It Remembers | claude-memory-settings | claude memory settings | AI Tools | published 2026-12-28 (why now: Claude now saves memory as separate topics while you chat, it is on by default for personal plans, and it turns on January 19, 2027 for Team and Enterprise members who have not chosen a setting, https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context) |
| 26 | How to Stop ChatGPT, Claude, and Gemini from Training on Your Chats | stop-ai-training-on-your-chats | stop ai training on my chats | AI Tools | published 2026-12-29 (why now: on November 30 Google split AI training from Search history, and the control is still rolling out, and several December guides cover the same opt-out question, https://blog.google/products-and-platforms/products/search/search-services-history-controls/) |
| 27 | Custom GPT Not Found? How to Rebuild It After the Retirement | custom-gpt-not-found | custom gpt not found | AI Tools | published 2026-12-30 (why now: OpenAI retired custom GPTs on December 11 and users who missed the migration are asking how to get instructions back, https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq and https://community.openai.com/t/migrate-to-plugin-button-never-appeared-lost-access-to-all-my-custom-gpt-instructions-after-december-11/1439560) |
