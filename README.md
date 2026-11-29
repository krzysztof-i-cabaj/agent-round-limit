# 🔁 Agent Round Limit — is your AI going in circles?

[![Video](https://img.shields.io/badge/YouTube-29_Nov_2026-FF0000)](https://youtu.be/ZP1OE0oraYw)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)]()
[![Dependencies](https://img.shields.io/badge/Dependencies-none-success)]()
[![Read only](https://img.shields.io/badge/Script-read--only-success)]()
[![License](https://img.shields.io/badge/License-MIT-F1C40F)](LICENSE)

> 🎯 The companion to the video **„My Agent Has a Round Limit”**: how to check whether your work with AI has turned into
> an endless round of fixes, and what to do about it. You need no special tools to start. 🇵🇱 [Wersja polska](README_PL.md)
>
> 🎬 Video (Polish, with an English audio track): https://youtu.be/ZP1OE0oraYw · 📖 [Glossary](docs/glossary.md) · ❓ [FAQ](#-faq)

## 🧩 The problem

You ask AI for a text and get something almost right. *Just tweak it a little. And again.* Nothing is broken, every answer
looks fine, and yet an hour later you are still on the same paragraph.

I call this a **revision loop**. It doesn't look like an error, it looks like work, and that's why nobody stops it.

Think of a painter you pay by the hour. A bit lighter. A bit warmer after all. Every coat is correct, nobody made
a mistake, and the money is gone before anyone can say the wall is finished.

Three words you will see here:

| Word | Meaning |
|---|---|
| **Agent** | The same kind of AI as in a chat, except it reads and changes files on its own, step by step |
| **Round** | One request with its answer |
| **Token** | A small piece of text. AI services count and charge in tokens; each reply reads the whole conversation again, so long conversations cost more |

The other words from the film (step, tool failure, error loop, hook, brake, threshold, subagent, reviewer rules file)
are explained with examples in the 📖 [glossary](docs/glossary.md).

## 🧭 Pick your path

| Your situation | Path |
|---|---|
| I only use AI in a chat | [Path 1: no tools](#-path-1-no-tools-any-ai-chat) |
| I use Claude Code and want the numbers | [Path 2: the script](#-path-2-the-script-claude-code) |
| I use Claude Code and prefer to run nothing from others | [Path 3: by hand](#-path-3-by-hand-claude-code) |

## 💬 Path 1: no tools (any AI chat)

1. Open your last long conversation with AI.
2. Count how many times you asked for a fix to the same thing.
3. More than five? That's a revision loop.

## 🤖 Path 2: the script (Claude Code)

Claude Code keeps every conversation in a `.jsonl` file in `~/.claude/projects`. The script only reads those files.
It changes nothing and sends nothing anywhere. With a long history it can take a minute or two.

1. Get the repo: the green **Code → Download ZIP** button, then unzip; or `git clone https://github.com/krzysztof-i-cabaj/agent-round-limit`.
2. Check Python: `python --version` (3.8 or newer; on Windows `py --version` works too).
3. In the repo folder, run:

```bash
python three_numbers.py
```

Example with **made-up numbers**:

```text
session   steps  max edits of 1 file  failures  file
1a2b3c4d    412                   12         6  chapter-2.md
5e6f7a8b    118                    3         1  notes.md

sessions: 2 | steps per session: median 265, max 412
revision loops (one file edited 5+ times in a session): 1 | record: 12
tool failures: 7 of 530 steps (1.3%)
```

Options: `--top 5` lists fewer sessions, `--threshold 3` changes what counts as a loop, `--dir <folder>` reads another folder.

**How to read it:**

| Number | What it says |
|---|---|
| Steps per session | How long the agent works in one conversation. One step is one tool call |
| Edits of one file | How many times the agent changed the same file. 5 or more is a revision loop |
| Tool failures | How many tool calls ended in an error, e.g. a missing file, a command that failed, a refused permission ([more in the glossary](docs/glossary.md)) |

Many edits and few failures is the pattern from the video: a loop of fixes, not a loop of errors.

**Your numbers may look worse than you expect.** The script reads your whole history, not one week, and it also counts
refused calls as failures. Editing one file five times can also be perfectly normal work: this is a hint, not a verdict.

The output shows file names from your projects, so check it before you share it.

## ✋ Path 3: by hand (Claude Code)

Pick one session file from `~/.claude/projects/<project>/`, then count the edits.

**Git Bash, Linux, macOS:**

```bash
grep -o '"id":"[^"]*","name":"Edit"' SESSION.jsonl | sort -u | wc -l
```

**PowerShell:**

```powershell
((Select-String -Path SESSION.jsonl -Pattern '"id":"[^"]*","name":"Edit"' -AllMatches).Matches.Value | Sort-Object -Unique).Count
```

This counts every `Edit` in the session, across all files, so treat it as a rough signal. The same block can appear twice
in a transcript, which is why the commands remove repeats. The script is more precise: it counts per file.

## 🛠️ What to do about it

These three rules work in any tool:

1. **After the fifth fix, stop.** Don't ask for a sixth.
2. **Write down from scratch what you really want, and start a clean conversation.** The old one drags all the earlier attempts along with it.
3. **Write a recurring note down once**, in one place, and paste it at the start. Template: [`templates/recurring-notes.md`](templates/recurring-notes.md).

The template, ready to copy:

```markdown
## What matters
- Example: keep answers short, no introductions.

## What to leave alone
- Example: do not change the file names.

## Mistakes already paid for
- Example: check the result by reading it back, not by assuming it worked.
```

With an agent, add one sentence to its instructions, for example to `CLAUDE.md` in your project folder
([`templates/agent-instruction.md`](templates/agent-instruction.md)):

```markdown
After 5 edits of the same file in one session, stop. Describe what keeps going wrong,
suggest a different approach, and wait for my answer before editing that file again.
```

That sentence is only a request, and an agent can forget it. Going further means counting outside the agent, for example with
a hook: a small script that Claude Code runs on every move of the agent. The video shows how that works in my setup.

## 📊 My numbers from the video

Something to compare with. One person, one computer, working mostly on videos, a course and scripts.

| Measure | Before the brake (1 week) | With the brake (11 days, everyday work) |
|---|---|---|
| Agent steps | 9,833 in 57 sessions | more than twice the work overall: 22.5k steps, 137 sessions |
| Tool failures | 1.6% | still below 2% |
| Revision loops (a file edited 5+ times in a session) | about 90, i.e. about 9 per 1,000 steps | just under 6 per 1,000 steps |
| Record edits of one file | 37 | 28 |
| Longest session | 1,406 steps | 442 steps |

Two big new tasks (a course and a security pack) are counted separately: they had more loops and the record rose to 52,
because I deliberately typed "continue". The brake asked 209 times in total. That's why I compare everyday work with similar
work from before the brake, not the raw totals.

## ❓ FAQ

**My numbers differ from the video. Is something wrong?**
Probably not. The script reads your whole history; my measurement in the video covered one week and came from a hook log.
Different work gives different numbers: code with tests loops less than texts, graphics or videos.

**The script says "No sessions found".**
Claude Code transcripts are not on this computer or live elsewhere. The default folder is `~/.claude/projects`
(on Windows `C:\Users\<you>\.claude\projects`). Point to another folder with `--dir`.

**I use ChatGPT, Copilot or Cursor. Will the script work?**
No, it reads only the Claude Code format. Use [Path 1](#-path-1-no-tools-any-ai-chat) and the rules in
"What to do about it": they work in any tool.

**Does the script send or change anything?**
No. It only opens files for reading and prints the result. It is about 100 lines, so you can read it before running it.

**Does it count subagents?**
No. It counts the main sessions in the project folders. Claude Code stores subagent work in separate files
(a `subagents` subfolder next to the session), which the script does not read.

**I got a lot of revision loops. What now?**
First check which file leads in the `file` column. If it is a text you keep polishing yourself, start with the three rules
above and the sentence for your agent. Five edits is a hint, not a verdict.

**Where is the brake from the video?**
It's my private hook and it is not in this repository. The simplest replacement is the [sentence for your agent](templates/agent-instruction.md).
The [glossary](docs/glossary.md) explains how a hook works.

## 📁 What's in this repository

| Path | What it is |
|---|---|
| `three_numbers.py` | The script, Python standard library only |
| `templates/` | The sentence for your agent and the notes template |
| `docs/glossary.md` | Glossary: every term from the film in plain words |
| `tests/` | Tests on made-up transcripts |

My own tools from the video are not part of this repository.

## ✅ Check that it works

```bash
python -m unittest discover tests
```

Expected result: `OK`. The tests use made-up files and never touch your real conversations.

## ⚠️ Good to know

- The transcript format belongs to Claude Code and may change. If the numbers look wrong, please open an issue.
- The threshold of five is a rule of thumb from my own work, not a measured limit for everyone.

## 🔗 Sources

- 🎬 Video "My Agent Has a Round Limit": https://youtu.be/ZP1OE0oraYw
- ▶️ The short where it started (two agents, more than 50 rounds in one night): https://youtube.com/shorts/REiUHLmleCI
- 📰 Anthropic, "Solving code review at Anthropic": https://claude.dev/blog/solving-code-review-at-anthropic/

---
Krzysztof Cabaj · KCB Consulting · MIT License
