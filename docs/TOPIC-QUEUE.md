# Topic queue

Every topic is written against the latest product state on the publish day: see
"Latest state only" in docs/POST-QUALITY-CHECKLIST.md.

Posts are written in this order, one per scheduled run. Take the first row whose
status is `todo`, write it to `content/posts/<slug>.md`, and change its status to
`published YYYY-MM-DD` in the same commit. If a topic turns out to be outdated or
unsupportable from official sources, mark it `skipped: <reason>` and take the next.

| # | Title (working) | Slug | Keyword | Category | Status |
|---|---|---|---|---|---|
| 1 | How to Use ChatGPT Projects to Keep Work Separate | chatgpt-projects-guide | chatgpt projects | AI Tools | published 2026-12-11 |
| 2 | Claude Projects: What to Put in Project Knowledge | claude-projects-knowledge | claude projects | AI Tools | published 2026-12-11 |
| 3 | ChatGPT Memory: What It Saves and How to Control It | chatgpt-memory-settings | chatgpt memory | AI Tools | published 2026-12-14 |
| 4 | ChatGPT Projects vs Claude Projects: Which to Use for Ongoing Work | chatgpt-projects-vs-claude-projects | chatgpt projects vs claude projects | AI Tools | published 2026-12-18 |
| 5 | Turn Meeting Notes into Action Items with AI | meeting-notes-action-items | ai meeting notes | Workflow | published 2026-12-19 |
| 6 | Why ChatGPT Ignores Your Custom Instructions (and How to Fix It) | chatgpt-ignoring-custom-instructions | chatgpt ignoring custom instructions | AI Tools | published 2026-12-23 |
| 7 | ChatGPT vs Claude vs Gemini for Long Documents | chatgpt-claude-gemini-long-documents | best ai long documents | AI Tools | todo |
| 8 | Gemini Gems Are Now Skills: How to Find and Rebuild Yours | gemini-gems-to-skills | gemini gems to skills | AI Tools | todo |
| 9 | A Prompt Template for Summarizing Long PDFs | summarize-long-pdf-prompt | summarize pdf ai | AI Tools | todo |
| 10 | How to Export Your ChatGPT Chat History and Data | export-chatgpt-chat-history | export chatgpt chat history | AI Tools | todo |
| 11 | How to Delete Your Gemini History and Control What Google Keeps | delete-gemini-history | delete gemini history | AI Tools | todo |
| 12 | How to Stop AI from Making Things Up | reduce-ai-hallucinations | ai hallucinations | AI Tools | todo |
| 13 | Claude Usage Limits: What "Limit Reached" Means and How to Plan Around It | claude-usage-limits | claude usage limit | AI Tools | todo |
| 14 | How to Schedule Recurring Prompts in Gemini | gemini-scheduled-prompts | gemini scheduled actions | AI Tools | todo |
| 15 | Use AI to Clean Up Messy Spreadsheet Data | ai-clean-spreadsheet-data | clean data with ai | Workflow | todo |
| 16 | How to Share a ChatGPT Conversation (and Stop Sharing It) | share-chatgpt-conversation | share chatgpt chat | AI Tools | todo |
| 17 | What Not to Paste into ChatGPT: A Privacy Checklist | ai-privacy-checklist | chatgpt privacy | AI Tools | todo |
| 18 | Write Better Emails Faster with a Reusable Prompt | ai-email-prompt-template | ai email prompt | Workflow | todo |
| 19 | Research a Topic with AI Without Losing Sources | ai-research-with-sources | ai research sources | Workflow | todo |
| 20 | A Weekly Review Routine Using an AI Assistant | ai-weekly-review-routine | ai weekly review | Workflow | todo |
| 21 | Get Useful Feedback on Your Writing from AI | ai-writing-feedback-prompt | ai writing feedback | Workflow | todo |
| 22 | Turn a Rough Outline into a First Draft with AI | outline-to-draft-ai | ai first draft | Workflow | todo |

Rows 4-16 put search-intent topics (comparisons, "how to fix", "how to export") ahead of
general workflow topics, because those match what people type into Google. The old
custom GPTs topic was dropped.

When all rows are done, propose 5 new non-duplicate topics in the same style, add
them as `todo`, and continue.
