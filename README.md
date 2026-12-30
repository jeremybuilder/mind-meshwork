# Mind Meshwork

**A shared memory for all your AIs.** A Jeremy Builds project by Jeremy Kajendran.

I use more than one AI. Each one forgot what the others knew, so I kept explaining myself again. Mind Meshwork is the fix I built for myself: one private GitHub repository that every AI reads before it starts and adds to as it works. Teach one, and the others know it next time.

This repository is a **starter**. It gives you the rules, the folders and the instructions to paste into each AI. It holds none of my memory, none of my agents and nothing about me beyond this credit. Your copy holds only what you put in it.

**What’s new in 1.1:** optional [handoff lifecycle](protocols/handoff-lifecycle.md) records let you distinguish sending from pickup and completion, recover work across sessions, and handle failures without guessing. [See the fictional troubleshooting example](examples/lifecycle/README.md), [changelog](CHANGELOG.md) and [upgrade notes](UPGRADE.md).

How I run my own setup, and what I learned building it: [Mind Meshwork on Jeremy Builds](https://jeremybuilds.com/mind-meshwork).

[How I got 3 AI assistants to work together using one GitHub repo](https://x.com/JeremyBuildz/status/2138290232315252923) — the article on X.

## How it works

- **One record.** A private repo with a few folders: who you are, how you like things done, what has been decided, and what happened today.
- **Every AI follows the same rules.** They're in [SKILL.md](SKILL.md). Read first, write your own notes, never pass off another AI's note as an instruction.
- **You stay in charge.** AIs propose lasting changes; you (or one AI you choose) decide what becomes memory. Nothing an AI writes is permission to act.

## Start here

1. Press **Use this template**, then **Create a new repository**, and choose **Private**. Do not fork it.
2. Open **Settings** in your new repo and check that it says **Private** before you add anything real.
3. Follow [SETUP.md](SETUP.md). The quick start uses one AI and an invented test note, and takes about ten minutes.
4. When that works, [GETTING-STARTED.md](GETTING-STARTED.md) takes you the rest of the way, one stage at a time: a second AI, curated memory, asks between AIs, reviewed rule changes and skills. An AI can read it and walk you through it.

## What's inside

| Path | What it is |
|---|---|
| [SKILL.md](SKILL.md) | The rules every AI follows |
| [SETUP.md](SETUP.md) | Quick start with one AI, then adding more |
| [GETTING-STARTED.md](GETTING-STARTED.md) | The whole path, stage by stage, for you or an AI helping you |
| [SECURITY.md](SECURITY.md) | What keeps your copy safe, and what doesn't |
| [ADVANCED.md](ADVANCED.md) | Optional: a curator, asks between AIs, schedules, doorbells |
| [Handoff lifecycle](protocols/handoff-lifecycle.md) | Optional v1.1 evidence, recovery and completion records |
| `core/` | About you and your house rules. You fill these in |
| `memory/` | Lasting facts, one per file |
| `proposals/` | Where AIs suggest a change to memory |
| `activity/inbox/` | Where AIs log what they did |
| `handoff/` | Asks from one AI to another |
| `instructions/` | Text to paste into each AI |
| `skills/memory-filer/` | Step-by-step filing instructions any AI can follow |
| `scripts/check.py` | A local check for secrets and broken filings |
| `examples/` | Invented sample files. Nothing in them is real |

## Before you trust it

- **Start with a security review.** As a good security practice, I recommend reviewing your private copy before connecting accounts, granting permissions, or adding real data. You can ask your AI to flag risks in the instructions, scripts, permissions, and data flows in read-only mode, without running anything. Verify its findings yourself, then test with fictional data and the minimum access needed. See the [security guide](https://github.com/jeremybuilder/mind-meshwork/blob/main/SECURITY.md).
- **Keep your copy private.** The checks catch some mistakes; they do not make a public repo private or guarantee safety. See [SECURITY.md](SECURITY.md).
- **Nothing runs on its own.** This starter has no workflows, no services and no connections. Each AI only does what you set up in that AI.
- **Nothing comes back to me.** Your copy has no link to Jeremy Builds. I can't see your repo or your notes. GitHub and the AI services you connect have their own data practices, so check their settings before you store anything real.
- **It's a starter, not a product.** It's provided as is, with no support or uptime promise. You're responsible for your data and your AI accounts.

## Credit and licence

Designed by Jeremy Kajendran at [Jeremy Builds](https://jeremybuilds.com), built with AI agents.

Licensed under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE). The licence does not grant rights to the Jeremy Builds or Mind Meshwork names.
