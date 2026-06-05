# Build Client Folder

**Trigger:** Runs automatically when a client is mentioned and `clients/[client]/` does not exist. Also runs when the user says "new client", "set up [client]", or "I'm writing for [client]" and no folder is found.

**Tool requirements:**
- **Page fetching:** this skill needs *live* pages (current, JavaScript-rendered), especially for pricing and competitor data. If you have a live-fetch MCP tool installed, use it. Otherwise use WebFetch — but know it may return cached or non-JS content, so figures behind a JavaScript pricing toggle may not appear. Either way, when you can't confirm a figure against a live page, flag it explicitly rather than carrying a stale number.
- **WebSearch:** for competitor discovery, external reviews (G2, Reddit, Capterra), and company news.

---

## Phase 0 — Intake

Ask the user for these if not already clear from context:

1. Client name and website URL
2. What they sell (SaaS, services, marketplace, hardware, etc.)
3. Who they sell to (if not obvious from the URL)
4. Main competitors (if they know — you will research more yourself)

If the user drops a URL without context, start Phase 1 immediately and ask any missing questions in one batch afterward. Do not wait.

Confirm the folder slug before creating anything: lowercase, hyphenated, no spaces. Example: Acme Corp → `acme-corp`, North Star Apps → `north-star-apps`.

---

## Phase 0.5 — Check for an existing flat KB and deepen it

Before fetching a single live page, check whether a flat KB already exists at `clients/[client].md`.

**If it does not exist:** skip this phase and proceed to Phase 1.

**If it does exist:** do not archive-and-ignore it. It contains research that is still partially accurate. The job is to extract everything useful, expand it with live research, and fold it into the proper folder files. Work through this sequence:

### Step 1 — Extract the flat KB into a section inventory

Read `clients/[client].md` in full. Map every section to the folder file it belongs in:

| Flat KB section | Goes into |
|-----------------|-----------|
| Product overview, what it does | `index.md` (one-para overview) + `product-features.md` |
| Core features | `product-features.md` |
| Pricing / plans | `pricing-and-plans.md` — mark every figure as `[VERIFY — carried from flat KB, date unknown]` |
| Use cases | `use-cases.md` |
| ICP / target customer | `icp.md` |
| Structured ICP profiles | `icp.md` |
| Positioning map | `positioning.md` |
| Feature → pain point map | `pain-points.md` (cross-link to `positioning.md`) |
| Competitors | `competitors/index.md` + one `competitors/[name].md` per rival |
| Blog themes | `blog-research.md` (seed — expand with live sitemap) |
| Testimonials / reviews | `testimonials.md` |
| Case studies | `case-studies.md` |
| Voice / terminology | `voice.md` |
| YouTube / help docs | `product-features.md` (merge useful findings) |
| Content strategy | `content-gaps.md` (carry the angles; live research adds gaps) |
| Last updated date | `index.md` research log — note the flat KB date as "pre-existing research as of [date]" |

### Step 2 — Flag what needs live verification

Anything in the flat KB that was written from a cached fetch, assumption, or a date more than 90 days ago is potentially stale. Mark these categories in the relevant files with `[VERIFY — from flat KB, check live before publishing]`:
- All pricing figures and plan structures
- Named feature claims (especially "no X" or "only Y" capability statements)
- Named customer counts, team size, funding status
- Any competitor claims (pricing, features, integration direction)

### Step 3 — Continue to Phase 1 for live expansion

Use Phase 1 to re-fetch the pages that hold the most drift risk (pricing, features, competitor pages, sitemap for new content) and update the folder files as you go. Do not re-copy unchanged content from the flat KB — merge and upgrade. When a live fetch confirms a flat KB claim, remove the `[VERIFY]` flag. When it contradicts one, correct it and note what changed in `index.md`'s "What changed" section.

Move the original flat file to `clients/[client]/_archive-flat-kb-[date].md` only after the folder files are written and the content is fully folded in.

---

## Phase 1 — Map the site

Fetch the following in this order (use your live-fetch tool if you have one, otherwise WebFetch). For each page: extract exactly what is there. Copy product names, pricing figures, and feature names verbatim — do not paraphrase the client's own language, because that language goes directly into article drafts.

1. `[url]/robots.txt` — note any sitemaps and disallowed paths
2. `[url]/sitemap.xml` — extract page URLs, prioritise product, pricing, customer, and blog pages
3. **Homepage** (`[url]/`) — exact headline, subheadline, tagline, hero copy, who they say they are
4. **About/Company** — founding story, mission, team size, company milestones, any notable facts
5. **Product/Features page(s)** — every feature listed, exact product names, what each feature does, who it is for
6. **Pricing page** — all tiers, exact prices (monthly and annual both), what each tier includes, usage limits, enterprise/custom tier notes, any free trial or freemium offer
7. **Customers/Case studies** — every named customer story: company name, challenge, outcome, specific number or timeline
8. **Testimonials** (on-page) — verbatim quotes with name and title
9. **Blog** — fetch the 10–15 most recent posts. For each: title, topic, who it is written for, approximate date
10. **Integrations** — every integration listed, grouped by category if possible
11. **Comparison pages** — fetch any `/vs/[competitor]` or `/alternatives` pages. Copy their exact framing and claims
12. **Help/docs homepage** — what problems they document, what categories exist (surface level only)

If any page is behind a login wall, flag it clearly in Phase 6. Do not guess at the content.

---

## Phase 2 — External research

Run these WebSearches and read the results:

1. `site:g2.com "[client name]"` — read top 3–5 review pages. Extract: overall score, most praised features, most common complaints, verbatim user quotes (positive and negative both)
2. `site:capterra.com "[client name]"` — same extraction
3. `"[client name]" site:reddit.com` — read the top threads. Extract: how users describe the product in their own words, what they praise, what frustrates them, what alternatives they mention
4. `site:trustpilot.com "[client name]"` — if the product type warrants it (consumer-facing or SMB tools)
5. `"[client name]" funding OR acquired OR launched OR raised` — company news, milestones, announcements
6. `"[client name]" YouTube channel` — if found, note the URL. Fetch transcripts from the 5 most relevant videos. Pull: product explanations, customer stories, founder language, any claims made about outcomes

---

## Phase 3 — Competitor identification and deep research

### Step 1: Identify competitors

Run these WebSearches:
- `"[client name]" competitors`
- `"[client name]" alternatives`
- `"[client name]" vs`
- `best [product category] software [year]`

Also check the sitemap from Phase 1 for any `/vs/[competitor]`, `/alternatives`, or `/[competitor]-alternative` pages the client publishes — their own framing of each rival is primary source material and often surfaces competitors the search results miss.

Compile the top 5–7 competitors. Cross-reference both sources.

### Step 2: Deep-dive each competitor

For each competitor on the final list:

**Fetch their key pages** (live-fetch tool if available, otherwise WebFetch):
1. Homepage — exact headline and subheadline, who they say they are, their positioning
2. Pricing page — all tiers, exact prices (monthly and annual), what each includes. Flag as `[VERIFY — pricing changes]` with fetch date
3. Features/product page — full feature list

**WebSearch for external signal:**
- `site:g2.com "[competitor name]"` — top complaints and praise
- `"[competitor name] vs [client name]"` — how they position against your client

**Record for each competitor:**
- Their exact positioning (verbatim headline and subheadline)
- Full feature list
- All pricing tiers, labelled monthly vs annual
- Their ICP — who they are actually built for
- What their customers love (from G2/Capterra)
- What their customers hate
- How they frame themselves against the client
- Where the client wins against them
- Where this competitor is stronger

---

## Phase 4 — Build the folder

Create `clients/[client]/` and write every file below in full. No placeholders. No "[add later]". If a fact cannot be verified from a live source, flag it as `[UNVERIFIED — check primary source before publishing]` and note which page it should come from.

---

### `clients/[client]/index.md`

The working surface. Written for fast orientation. Contains:

- **One-paragraph company overview** — what they do, who they serve, where they sit in the market
- **File map** — one line per file in this folder: what it covers and when to open it
- **Quick reference** — pricing tiers (summary), top 5 competitors by name, ICP in one sentence, brand voice in one sentence
- **Research log** — date researched, every URL live-fetched, any pages that were inaccessible

---

### `clients/[client]/product-features.md`

Every feature the product has. For each feature:
- Exact feature name (as the client uses it — copy it verbatim)
- What it does in plain language (2–3 sentences)
- Which user type benefits from it
- Any limitations flagged in reviews or help docs
- Plan tier it appears in (if pricing page was clear)

Group by product area if the product is complex.

---

### `clients/[client]/pricing-and-plans.md`

Live-fetched from the pricing page. For each tier:
- Exact tier name
- Monthly price and annual price (both, labelled separately)
- Every feature included
- Usage limits: seats, projects, storage, API calls, whatever applies
- What changes between tiers
- Enterprise or custom tier notes
- Free trial or freemium details
- Date fetched (pricing changes — this matters)

---

### `clients/[client]/positioning.md`

- Verbatim headline and subheadline from homepage
- Their tagline
- The problem they say they solve
- Who they say they are for
- How they describe themselves against competitors (from comparison pages)
- Their stated differentiators
- What they never say about themselves — inferred from gaps and from how competitors frame them

---

### `clients/[client]/icp.md`

One profile per distinct buyer type found in the research. For each:
- Job title(s)
- Company size and type
- Their current situation (what is happening in their world that makes them look for this product)
- Specific pains — written in their language, not the client's marketing copy. Pull verbatim phrases from G2, Capterra, Reddit where possible
- What they search for before finding this product
- What they need to see or believe before they buy
- Real examples or quotes from reviews where available

---

### `clients/[client]/use-cases.md`

Specific scenarios the product solves. For each:
- The exact situation (concrete, not generic)
- Which ICP profile it applies to
- What the product does in that situation, step by step
- Any case study, testimonial, or customer quote that proves it works

---

### `clients/[client]/pain-points.md`

The real problems this product addresses. Sourced from G2/Capterra reviews, Reddit, and the client's own use-case pages. Group by ICP. Use verbatim language wherever possible — this vocabulary belongs in article drafts, not paraphrased summaries.

For each pain:
- The pain in the customer's own words
- Which ICP experiences it
- How severe it is (minor friction vs deal-breaker, based on review frequency and language intensity)
- What the product does about it

---

### `clients/[client]/voice.md`

Inferred from reading 10–15 blog posts and all marketing copy. Write this file to answer: how does this client sound, and how should an article written for them sound?

Cover:
- Tone: formal or casual, direct or nurturing, confident or hedging
- Sentence length patterns: short and punchy, or longer and explanatory
- Words and phrases they use repeatedly (extract exact examples)
- Words and phrases they never use
- How they refer to their own product (always by name, or "the platform", or "we")
- How they talk about competitors: do they name them, imply them, or avoid them entirely
- How technical they get with their readers
- Personality markers: humour, warmth, authority, urgency

---

### `clients/[client]/blacklist.md`

Things to never put in articles for this client:

- Competitor names to avoid entirely (or to mention only in specific framing)
- Product claims that are disputed or unverified from reviews
- Pricing framings that could backfire (e.g. if their pricing is a sore point in reviews, do not call it "affordable" without evidence)
- Topics that reviews show are ongoing frustrations the client has not addressed
- Any language that contradicts how they position themselves

---

### `clients/[client]/case-studies.md`

Every named customer story found on their site, in their blog, or in their content. For each:
- Customer name and company type
- Challenge they faced (specific, not generic)
- How they used the product
- Specific outcome: a real number, a real timeline, a real before/after
- Verbatim quote with name and title
- Source URL

If no formal case studies exist, pull the best evidence from G2/Capterra reviews that name specific outcomes. Flag these as review-sourced.

---

### `clients/[client]/testimonials.md`

All testimonials from homepage, G2, Capterra, Trustpilot, and any other review sources. Group by theme — for example: ease of use, time saved, specific feature praise, onboarding, support quality. For each: verbatim quote, name, title, source.

---

### `clients/[client]/blog-research.md`

Every article on their blog that was found. For each:
- Title
- URL
- Topic and angle
- Target ICP (infer from the article if not stated)
- Approximate word count
- Date (if shown)

This file exists to prevent writing angles they have already covered, and to surface what is missing.

---

### `clients/[client]/content-gaps.md`

Topics competitors cover that this client has not. Topics their ICP searches for that nobody in the space has covered well. For each gap:
- The keyword or topic
- The search intent
- Which competitors (if any) have covered it, and how well
- Why it matters for this ICP

---

### `clients/[client]/competitors/index.md`

Summary table:

| Competitor | One-line positioning | Pricing range | Biggest strength | Biggest weakness |
|---|---|---|---|---|

Plus a brief paragraph on the competitive landscape overall: who owns what in the market, where the client has the clearest advantage, where the fights are closest.

---

### `clients/[client]/competitors/[competitor-name].md`

One file per competitor. Contains:

- **Positioning** — verbatim headline and subheadline from their homepage
- **Features** — full list from their product/features page
- **Pricing** — all tiers, exact prices, monthly and annual labelled, date fetched
- **ICP** — who they are built for, in their own words
- **What customers love** — from G2/Capterra, verbatim where possible, grouped by theme
- **What customers complain about** — same sourcing, grouped by theme
- **How they frame themselves vs [client]** — pulled from their comparison pages or review positioning
- **Where [client] wins** — honest assessment based on features, pricing, and reviews
- **Where this competitor wins** — honest assessment of where they are genuinely stronger
- **Exploitable weaknesses** — where their customer complaints create an opening for [client]'s articles to address a real pain without naming the competitor directly

---

## Phase 5 — Draft Layer 2 voice entry

After building the folder, draft a Layer 2 entry for `style-guides/voice-rules.md` using the blank template at the bottom of that file. Cover:

- Spelling: American or British
- Byline/voice: first person "I", brand "we", or third-person brand name
- Personality dial position: where on the scale from full personal to plain brand voice
- Product naming rules: what the product is called at first mention and subsequent mentions
- Any content requirements: recurring themes, proof points, CTAs
- Edit pass assigned

Present this draft to the user. Ask them to confirm or edit before adding it to `voice-rules.md`. Do not write it into the file without their approval.

---

## Phase 6 — Confirm and flag

Report back with:

- A checklist of every file created with its path
- Anything that could not be verified — exact item, which page it should come from, what to do about it before publishing
- Any competitor whose pricing page was behind a login wall or returned no content
- Any pages that failed to fetch
- A one-paragraph summary of what is now known about this client: what they do, who they are for, where they win, what to watch out for

Then hand off to the article workflow. The folder is built. Research starts from what is in it.
