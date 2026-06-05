# B2B Content Writing System

A Claude Code workflow for producing exceptional, deeply-researched B2B content. Deep research, SERP analysis, AIO feedback loops, and client knowledge bases — the same system used to write for B2B SaaS brands.

Built by [Peace Akinwale](https://peaceakinwale.com). See [ABOUT.md](ABOUT.md) for background.

---

## What you need

- **Claude subscription** — Pro or higher (the research workflow is token-intensive; expect heavier usage than regular chat)
- **Claude Code** — the CLI tool. Install from [claude.ai/code](https://claude.ai/code) (there's a desktop app — no terminal needed)

---

## Getting started

**1. Clone this repo**

Ask Claude to clone it for you:

> "Clone this repo and set it up: https://github.com/[repo-url]"

Or manually:

```
git clone https://github.com/[repo-url] writing-starter-kit
```

**2. Open Claude Code inside the folder**

In the desktop app: File → Open Folder → select `writing-starter-kit`

In the terminal: `cd writing-starter-kit && claude`

**3. Say something like:**

> "I want to write for [your client name]"

Claude will build a knowledge base for that client and walk you through the full workflow — research, outline, draft, edit. No setup required.

---

## First time? Start here

The first time you open the folder, Claude will greet you and explain the system. You don't need to configure anything. The system sets itself up as you work.

---

## What builds up over time

As you write for clients, these folders fill with your own data:

- `clients/` — knowledge bases, one folder per client. Built automatically when you start your first article
- `memory/` — session notes and corrections Claude saves as it learns your preferences
- `content/` — finished articles as markdown files
- `reference-articles/` — your quality benchmark article (see `reference-articles/README.md`)

These folders are excluded from git so your client data stays local.

---

## Pulling updates

This repo receives workflow improvements over time. Pull them with:

```
git pull
```

Your `clients/`, `memory/`, and `content/` data is excluded from git and won't be affected.

> If you've edited any shared files (`skills/`, `style-guides/`, `niche-context/`, `CLAUDE.md`), a pull may produce merge conflicts on those files. Resolve them by keeping your changes and discarding the incoming ones, or the reverse — your call.

---

## Usage limits

The research workflow runs multiple parallel web searches plus AIO passes. On a Claude Pro subscription you may hit usage limits mid-session on longer articles. If that happens, wait for the limit to reset (usually a few hours) and continue where you left off.

---

## License and credit

This system is released under [CC BY 4.0](LICENSE). Use it freely — including for client work — as long as you credit the original author.

Built by Peace Akinwale — [peaceakinwale.com](https://peaceakinwale.com)
