# Build Client Knowledge Base

Your job is to crawl a client's digital presence and build a comprehensive knowledge base for that client. This KB will be used in every future article written for them.

## Two KB shapes — pick before you start

**Flat (`clients/[client].md`)** — one markdown file. Use for simple clients: a single product, a single buyer, no need for screenshots or multi-file research.

**Folder-based (`clients/[client]/index.md`)** — a directory containing the master `index.md` plus subfolders for `research/`, `screenshots/`, and `scripts/`. Use when:
- The client has 3+ products or product lines
- You need to compare against 5+ competitors
- The research naturally splits into 4+ topical files (company, reviews, competitors, industry context, docs, customer voice, team voice, etc.)
- You want screenshots of marketing pages preserved
- You expect to write 8+ pieces over time and the KB will grow

When in doubt, default to flat. Upgrade to folder-based by moving the file: `mv clients/[client].md clients/[client]/index.md`. The orchestrator looks for `clients/[client]/index.md` first, then `clients/[client].md` — both work.

## Instructions

### Step 1 — Identify the client domain
From the brief, identify the client. Map the client name to their domain:
- Use the company name as the folder slug (e.g., `acme-corp` → `acmecorp.com`)
- For compound names, use hyphens: `my-client` → `myclient.com`

### Step 2 — Discover the site structure
1. Fetch `https://[domain]/robots.txt` — note any sitemaps listed and disallowed paths
2. Fetch `https://[domain]/sitemap.xml` (or sitemap_index.xml if listed in robots.txt)
3. From the sitemap, identify and prioritize URLs in this order:
   - Product / features pages
   - Use case / solution pages
   - Pricing page
   - Integration pages
   - Help / documentation pages (including subdomains like help.[domain])
   - Blog (top 10 most relevant posts)
4. Also check for subdomains: try fetching help.[domain], docs.[domain], support.[domain]

### Step 3 — Run the feature crawl first
Before manual page reading, run:

`python scripts/feature_crawl.py [domain]`

Read the generated markdown in `tmp/feature-crawls/[domain].md` and use it to build:
- A complete feature/product page inventory
- Pricing and plan coverage
- Integration coverage
- Source links you can verify later

This is the base layer for the KB. Do not rely only on a few manually chosen pages when the product is complex.

### Step 4 — Crawl priority pages
Fetch each priority page. From each, extract:
- What the product/feature does
- Who it's for (use cases, ICP)
- Key terminology and product language they use
- Pain points they address
- Any specific numbers, claims, or differentiators

### Step 5 — Find YouTube channel
Search the web for "[client name] YouTube channel" or "[client name] site:youtube.com"
- If found: note the channel URL
- Find the 5 most recent and most relevant videos
- Use yt-dlp to download transcripts: `python -m yt_dlp --write-auto-sub --sub-lang en --skip-download --output "tmp/%(id)s" [video_url]`
- Read the transcript files from tmp/ and extract key insights, product explanations, customer stories, and expert quotes
- Clean up tmp/ files after reading

### Step 5.5 — Ask for positioning documents, then crawl if needed

Before writing the KB, ask the user:

> "Do you have any positioning documents, content playbooks, case studies, or strategy files for [client]? Drop them here — I'll fold them into the KB so the SERP analysis can use them."

**If they provide files:** Read them fully before writing the KB. These documents — especially positioning playbooks and case studies — are higher-fidelity than anything crawlable from the website.

**If they provide nothing, or the context is thin (no ICP detail, no case studies, no differentiation language):** Do not stall. Run the inference crawl instead:

1. **Crawl use-case and audience pages** — fetch `/use-cases`, `/solutions`, `/customers`, `/case-studies`, `/for-[audience]` variants. Extract: who the client says they serve, what problems they name, language they use to describe those problems.

2. **Crawl the blog for audience signals** — fetch 5–8 recent or top posts. Note: who are the articles written for, what problems do they address, which personas appear as characters in the examples.

3. **Crawl review sites for verbatim customer language** — run these searches and read the results:
   - `site:g2.com "[client name]"` — read the top 3–5 review pages, extract verbatim pros/cons/use cases
   - `site:capterra.com "[client name]"` — same extraction
   - `"[client name]" site:reddit.com` — read top threads, extract how customers describe the product and their problems in their own words

4. **Infer the structured KB sections** from all of the above:
   - **Structured ICP Profiles**: synthesize buyer types from use-case pages + review site customer descriptions
   - **Positioning Map**: infer from how the client frames itself on product pages vs. how reviewers compare it to alternatives
   - **Feature → Pain Point Map**: build from feature pages + G2/Capterra pros (each "pro" is a pain that feature solves)

5. **Flag every inferred item** with `[INFERRED — verify with client]` so you know what came from the website/reviews rather than a primary source.

This crawl fallback ensures the three KB sections required for serp-analysis.md (Structured ICP Profiles, Positioning Map, Feature → Pain Point Map) are never left blank, even when the client hasn't shared internal documents.

### Step 6 — Build the knowledge base

**Pick a shape (see "Two KB shapes" at the top of this skill).** Most clients are flat — save to `clients/[client].md`. For complex clients with multiple products, deep competitive landscapes, or where you've split research into multiple files, use the folder shape: save to `clients/[client]/index.md` and store research files in `clients/[client]/research/`, screenshots in `clients/[client]/screenshots/`, and any helper scripts in `clients/[client]/scripts/`.

For folder-based KBs, the `index.md` is a synthesis — it pulls the most actionable findings from the research files into one navigable working surface. The `research/` files remain the deep references; the synthesis cites them.

Save the (flat or index) file with this structure:

```
# [Client Name] Knowledge Base

## Product Overview
[2–3 paragraph summary of what they do, who they serve, their core value proposition]

## Core Features
[List each major feature with a 2–3 sentence description of what it does and who benefits]

## Use Cases
[Specific scenarios their product solves — be concrete]

## Target Customer (ICP)
[Who buys this, their role, their pain points, what they care about. Include buyer types that DO and DO NOT fit.]

## Structured ICP Profiles
[One entry per distinct buyer type. For each: Role, Company size/type, Situation, Specific pains (in their language), Real examples or quotes if available, Win state, Content preference (MOFU/BOFU topics they respond to). This section powers SERP analysis — be specific, not generic.]

## Key Terminology
[Words and phrases the client uses that should appear naturally in articles]

## Pricing / Plans
[If publicly available]

## Integrations
[What tools they connect with — important for comparison and use-case articles]

## Differentiators
[What makes them different from competitors, in their own language]

## Positioning Map
[What angles this client owns in the SERP, what competitors own, what's genuinely unclaimed. Include hard rules about what the product IS and IS NOT — these come from the client's own playbook or positioning docs. This section is required for SERP analysis.]

## Feature → Pain Point Map
[Table format: Feature | ICP | Pain solved | Proof (case study or quote). Connects product capabilities to specific ICP pains. Built from case studies, help docs, and use case pages. Required for SERP analysis.]

## Content Strategy
[Approved content formats (MOFU/BOFU), language to rotate, competitor framing rules, formatting rules specific to this client. Source from the client's content playbook if available.]

## Blog Themes
[What topics they publish about — signals what content they value]

## YouTube Insights
[Key insights, quotes, and product explanations extracted from video transcripts]

## Help Documentation Insights
[Key how-tos, common user problems, and feature explanations from help docs]

## Case Studies
[Verbatim case studies from the client's website or provided by the user. Include: company name, industry, challenge, solution, key benefits, and exact quotes. These are evidence for the Feature → Pain Point Map and product section writing.]

## Last Updated
[Date crawl was performed]
```

### Step 7 — Confirm
Tell the user the actual save path:
- Flat KB: "Client knowledge base built for [client]. Saved to `clients/[client].md`. Continuing with research."
- Folder-based KB: "Client knowledge base built for [client]. Saved to `clients/[client]/index.md` with deep research in `clients/[client]/research/`. Continuing with research."
