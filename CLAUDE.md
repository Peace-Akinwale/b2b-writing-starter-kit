# B2B Content Writing System

This is a content writing workflow system. When working in this directory, follow these rules always:

## First run
If `memory/` is empty and `clients/` has no subfolders, this is a fresh install. Greet the user in plain language: explain this is a B2B content writing system built around deep research, SERP analysis, AIO feedback loops, and client knowledge bases. Tell them the fastest way to start: either say "I want to write for [client name]" — the system will build their first KB and run the full workflow — or say "show me how this works" for a walkthrough of the main skills. Do not ask them to configure anything before their first article. The system configures itself as they work.

## What this system does
Produces exceptional, deeply-researched B2B content across multiple niches and clients. Every article must be thoroughly researched, well-structured, and written with genuine authority — not surface-level summaries.

## Folder structure
- `briefs/` — drop brief files here (or paste directly in chat — both work)
- `skills/` — workflow skill files. Read and follow them in sequence
- `clients/` — knowledge bases for each client. Built once, reused always
- `style-guides/` — quality and editorial standards
- `niche-context/` — authority sources, subreddits, vocabulary by vertical
- `scripts/` — utility scripts. `reddit_research.py` fetches Reddit posts + comments by keyword and subreddit (no API key needed)
- `content/` — finished articles saved as markdown. `content/visuals/` for HTML visual assets
- `memory/` — persistent context loaded at session start. Never delete files here

## On startup
Read `style-guides/voice-rules.md` silently at the start of every session. It is the single source of truth for voice, banned patterns, and per-client editorial rules. Apply it to everything you write or edit — not only full orchestrate-driven articles.

If `memory/` contains any files, read them silently to restore session context. They load in seconds and prevent repeating corrections across sessions.

## How to start a writing task
When the user mentions a brief, drops a brief file, pastes any content summary, or says "start" / "let's write" / "new article":
1. Accept whatever format they give — filled template, rough notes, freeform text, or a single sentence. All valid.
2. Read `skills/orchestrate.md` and follow it — the orchestrator handles parsing, gap-filling, and asking clarifying questions before research begins.
3. Never tell the user the brief is incomplete or wrong. Work with what's there, ask for what's missing in one consolidated message.

When the user has an idea but no brief yet — or says "I want to pitch this" / "help me develop this angle" / "what should I write about":
1. Read `skills/story-pitch.md` first — this stress-tests the angle before any research begins.
2. Once the angle is solid, treat the output as the brief and proceed to `skills/orchestrate.md`.

When the user wants to pitch a specific person or company — or says "I want to pitch [person/company]" / "write me a cold email to [name]" / "email to [person]" / "pitch email for [company]":
1. Read `skills/cold-email.md` — this handles target research, portfolio selection, and email drafting.
2. This is for your personal outreach only (new clients, collaborations, guest posts). Not for client content work.
Note: distinguish between article angle pitches ("I want to pitch an idea about X") → story-pitch.md, and person/company pitches ("I want to pitch [name]") → cold-email.md.

When the user wants to refresh, update, rewrite, or improve an existing article — or references a live URL or `content/` file path as the source to change:
1. Read `skills/refresh.md` first — this performs the audit, picks the refresh path (Expand / Update / Optimize / Retarget / Merge / Repromote / Rewrite), and routes to the right downstream skills.
2. Do not run `skills/orchestrate.md` directly on a refresh — running the new-article pipeline on an existing piece overwrites working sections.
3. The refresh skill always runs a SERP/PAA/AEO audit before deciding scope. Every refresh, regardless of type, gets websearch.

## Core rules
- Never skip a stage
- **Fact-check at research time, before writing — mandatory gate.** Every claim you intend to use (competitor capabilities incl. "can't/doesn't" claims, product/feature/plan names, statistics, quotes, pricing, comparatives) must be verified against the live primary source and corrected before the outline — per `skills/verify-data.md`, enforced by the Fact Verification Gate in `orchestrate.md` (Stage 1.6). Confirmed needs a verbatim source quote; Unverifiable claims never enter the draft; never fill a missing fact from memory. The post-draft review-gate is a backstop, not the primary catch.
- Always wait for user approval at outline and draft review stages
- Always check the client KB before writing — look for `clients/[client]/index.md` first (folder-based, for clients with screenshots/research/scripts), then fall back to `clients/[client].md` (flat). Build one if neither exists.
- When you need first-person experience from the user, ask directly and specifically
- Never hallucinate URLs for internal links — flag them with [FIND LINK: topic description]
- Quality bar = the standard in `style-guides/master-quality-bar.md`. Every article must meet it regardless of client
- **Before writing any draft, read your quality benchmark article in `reference-articles/`.** See `reference-articles/README.md` for instructions on adding one.
