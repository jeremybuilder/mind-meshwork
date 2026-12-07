# Setup

The first goal is small: **one AI files one invented note into your private copy, and you can see it.** Add real context only after that works.

## What you need

- A GitHub account with two-factor authentication turned on.
- One AI that can write to a GitHub repo. Tools that work in a repo folder, such as Codex, Claude Code or Gemini CLI, can usually write. Many chat apps can only read a repo, so check yours. If your AI can only read, it can draft the note and you commit it yourself.
- No special computer. An always-on machine only matters later, for AIs that run their own scheduled jobs.

## Quick start: one AI

1. **Make your copy.** On the template repository's main page, press **Use this template**, then **Create a new repository**. Choose **Private**. Do not fork: a fork of a public repo can't be made private.
2. **Check it's private.** In your new repo, open **Settings** and confirm the visibility says **Private**. Do this before anything else.
3. **Give one AI access to this repo only.** Use the AI's own GitHub connection or app and choose **Only select repositories**. If it needs a token, use a fine-grained token for this one repo, with an expiry date. Grant only Contents (read-only, or read and write plus Pull requests for an AI that writes). Never grant Workflows or Administration, and never put a token in a remote URL. Check that it can't reach your other repos. Start read-only if you can.
4. **Point the AI at the rules.** Paste the text from `instructions/` for your AI into its standing instructions, with your repo name filled in. For tools that read files in the repo, `AGENTS.md`, `CLAUDE.md` and `GEMINI.md` already say the same thing.
5. **File a test note.** Ask the AI: *"Read SKILL.md, then file a test note in activity/inbox saying that Alex likes window seats. It's invented. Tell me the commit."* If your AI can only read, ask it to draft the note instead, then add the file and commit it yourself.
6. **Check it.** Open the commit the AI names and read the file. If it's there and matches, it works.
7. **Run the check.** On your computer, clone your copy and run `python3 scripts/check.py`. Fix anything it flags.

Once that works, fill in `core/about-me.md` and `core/house-rules.md` (or ask your AI to interview you and draft them for you to edit).

## Adding a second AI

Repeat steps 3 and 4 for the second AI. Then ask it: *"What did the other AI file in activity/inbox?"* If it can answer from the repo, your AIs now share one record. Then delete the test note.

Give each AI its own access, so you can remove one without touching the others.

## Where the instructions go

These products change, so check what yours supports today.

| AI | Where to paste the pointer |
|---|---|
| ChatGPT | Custom instructions, or a project's instructions. Codex reads `AGENTS.md` in the repo. |
| Claude | Profile preferences, or a project's instructions. Claude Code reads `CLAUDE.md`. |
| Gemini | Saved info or a Gem's instructions. Gemini CLI reads `GEMINI.md`. |
| Anything else | Whatever standing-instructions setting it has. |

Chat apps don't load repo files on their own. The pointer you paste is what tells them to look.

Some chat apps read a snapshot of the repo, not live files. If an AI doesn't see a recent commit, re-sync or re-attach the repo.

## Steps only you can do

- Create the repo and keep it private.
- Give each AI access, and store any token in that AI's own settings, never in the repo.
- Paste the instructions into each AI.
- Check each AI service's data settings (retention, training) before storing anything real.

Next, [GETTING-STARTED.md](GETTING-STARTED.md) walks through the rest stage by stage: a curator, asks between AIs, reviewed rule changes and skills. For schedules and doorbells, see [ADVANCED.md](ADVANCED.md). None of it is needed to start.
