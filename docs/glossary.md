# 📖 Glossary — My Agent Has a Round Limit

[![Film](https://img.shields.io/badge/YouTube-29.11.2026-FF0000)](https://youtu.be/ZP1OE0oraYw)
[![Terms](https://img.shields.io/badge/Terms_from_the_film-21-blue)]()
[![Language](https://img.shields.io/badge/Language-plain-success)]()

> 🎯 Every word from the film in a few sentences, with an example and no jargon. If something flashed by too fast in the
> film, it is explained here at a calm pace. 🇵🇱 [Wersja polska](glossary_PL.md) · ⬅️ [README](../README.md)

## 🤖 The agent and its work

| Word | What it means |
|---|---|
| **Agent** | The same kind of AI as in a chat, but with "hands": it reads files, changes them and runs commands on its own, step by step. Claude Code is an agent that works in the terminal. |
| **Tool** | One action the agent can perform: read a file (`Read`), change part of a file (`Edit`), write a whole file (`Write`), run a terminal command (`Bash`). The agent touches files only through tools. |
| **Step** (tool call) | One use of a tool, e.g. "read `chapter-3.md`". The smallest unit of work you can count. A request like "add a paragraph" is usually several steps: a read, an edit, sometimes a second edit. |
| **Round** | One request with its answer. In a chat: your message and the AI's reply. With an agent, one round can hold many steps. |
| **Session** | One conversation with the agent, from opening to closing. Claude Code saves every session in its own `.jsonl` file. |
| **Token** | A small piece of text the model works on: a word, part of a word or a character. AI services count and charge in tokens. With every reply the model reads the whole conversation again, so a long session costs more and more. |
| **Commit** | A saved version of the work in the git version control system. In the film it is the "medium round": a few steps ending with a save. |

## ⚠️ Errors and loops

| Word | What it means |
|---|---|
| **Tool failure** | A step that did not work: the tool returned an error instead of a result. Examples: the agent wants to read a file that does not exist; a terminal command ends with an error; an edit misses because the text it looks for is different in the file; you or a safeguard refuse permission for the step. In the session log such a result carries an `is_error` flag, and that is what the script counts. |
| **Failure rate** | Failures divided by all steps. In the film: 154 failures out of 9,833 steps, that is 1.6%. Few failures mean the agent's steps rarely break. They do not mean it does what you want. |
| **Error loop** | The agent tries, gets an error, tries the same way, error again. You see it right away: many failures and the same command repeated over and over. My measurement had almost none (the same command three times in a row: twice in a week). |
| **Revision loop** | Everything works, yet the work never ends: "fix it a bit more", "and again". Every step is correct, so this loop does not show up in errors. It shows up in how often the same file is changed. |
| **Edits of one file** | How many times in one session the agent changed the same file. From 5 up I call it a revision loop. The record in the film: 37 edits of one code file in one session, 0 failed. |
| **Loops per 1,000 steps** | The number of revision loops divided by the number of steps, times a thousand. It lets you compare periods with different amounts of work. In the film: about 9 before the brake, just under 6 with the brake in everyday work. |
| **Render** | Turning a video or graphics project into a finished file, e.g. an MP4. It takes a long time, so every "trial" render is an expensive round. That's why one of the brakes counts renders: after the third in one round of fixes, the agent shows the result and waits. |

## 🛑 Control

| Word | What it means |
|---|---|
| **Hook** | A small script that Claude Code runs on its own at a given event, e.g. before every tool use. It can record what happened, ask, or block the step. It runs next to the agent, so the agent cannot "forget" it. |
| **Hook log** | The record a hook keeps: every agent step with the time, the tool and the result. I counted steps, failures and edits from it. |
| **Brake** | My hook that counts edits of one file, renders and steps in a session. Past a threshold it stops the agent and makes it ask me whether to go on. A brake, not a lock: one "continue" and the work goes on. The brake's code is not in this repo. |
| **Threshold** | The number at which the brake asks, e.g. 5 or 10 edits of one file. It is a rule from my work, not a measured limit for everyone. Pick your own. |
| **Handoff** | A short note at the end of a session: what was done, what was decided, what the next step is. A new session starts from it instead of from a long old conversation. The third brake (about 300 steps or 5 tasks) ends exactly with a handoff and a new session. |
| **Subagent** | A helper agent the main agent hands one small task, e.g. one chapter. In the film the brake did not stop subagents, because the main agent decides about the next round. |
| **Reviewer rules file** | A file of comments I have already paid for once: what really matters, what not to report, which mistakes kept coming back. The reviewer agent reads it before every review, so an old comment does not have to be repeated in a new round. Starter template: [`templates/recurring-notes.md`](../templates/recurring-notes.md). |

## 🔗 Where it is in the repo

| Term | Where you count or use it |
|---|---|
| steps, edits of one file, failures | [`three_numbers.py`](../three_numbers.py), output explained in the [README](../README.md) |
| revision loop without tools | Path 1 in the [README](../README.md) |
| one sentence for the agent instead of a hook | [`templates/agent-instruction.md`](../templates/agent-instruction.md) |

---
Krzysztof Cabaj · KCB Consulting · MIT license
