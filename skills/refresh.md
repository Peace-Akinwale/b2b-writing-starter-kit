# Content Refresh

A refresh is not a new article. It is surgical work on an existing piece that already ranks, has accumulated backlinks, and has sections that are working. The job is to **preserve what works, replace what's rotten, and add what's missing** — never to regenerate from zero. Running the new-article pipeline on a refresh guarantees overwrite of working sections.

This skill is the discovery + audit + scoping layer that decides what kind of refresh is needed, then routes to the right downstream stages.

## When this skill runs

Trigger phrases that route here:
- "refresh," "update," "rewrite," "republish," "improve this article," "redo this piece"
- The user provides a URL of a live article they want refreshed
- The user provides a file path in `content/` and asks for changes
- The user describes the work as fixing or modernizing an existing piece, not creating new

If the request is genuinely a new article (no existing piece referenced), use `skills/orchestrate.md` instead.

## Inputs accepted

Any of these is valid input. The skill works with what's there and asks for what's missing.
- A live URL of the article being refreshed
- A file path in `content/` (e.g., `content/HV - What Is PPC Management.md`)
- A pasted full text of the existing article
- A freeform note ("update the keyword research piece")
- A structured refresh brief (see `briefs/refresh-template.md`)

Per-input handling:
- **Live URL:** WebFetch the page; save the fetched content into `tmp/refresh-source-<slug>.md` for the session
- **File path:** Read the file from `content/`
- **Pasted text:** Use directly
- **Freeform note:** Ask the user one consolidated question for the existing article source if not present

## Stage R0 — Intake and content-type detection

Run these silently before saying anything to the user.

1. **Pull the existing article content** into context. If it isn't accessible, stop and ask the user for the source.
2. **Identify the content type** — match against:
   - Listicle ("Best X tools," "N ways to," "Top X for Y")
   - Comparison (X vs Y, X alternatives)
   - How-to / tutorial (step-by-step process)
   - Thought leadership / opinion (opinion piece, framework essay)
   - Definitional / glossary ("What is X")
   - Statistics roundup (data-driven roundup)
   - Hybrid (e.g., a definitional piece with embedded comparison) — note both
3. **Identify primary keyword** — from the article's H1, URL slug, or meta if available; from `briefs/` if a brief exists; from the existing article's body if neither
4. **Identify the client** — from the file path, brief, or article context. Look up the KB in resolution order: `clients/[client]/index.md` first (folder-based), then `clients/[client].md` (flat).
5. **Check for an existing refresh brief** — if `briefs/refresh-<article-slug>.md` (or any `briefs/` file referencing this article) exists, read it. The brief may already specify the path, scope, or preservation constraints.
6. **Confirm context loaded:**
   - `style-guides/master-quality-bar.md`
   - `style-guides/voice-rules.md`
   - The relevant `niche-context/<niche>.md` — `seo-content.md`, `b2b-saas.md`, or `devtools-qa.md` based on detected client/topic
   - `clients/<client>/index.md` (folder-based KB) or `clients/<client>.md` (flat KB) if either exists — check folder-based first. Skip without a KB; the audit can proceed.

State the detected content type and primary keyword in one line before proceeding to audit.

## Stage R1 — The 5-step audit (mandatory for every path)

The audit determines the refresh scope. Skipping or shortcutting it is the failure mode that produced the bad HV refresh.

### Step 1 — Read the existing article in full
Don't skim. Hold the full piece in context. Note the structure (H2 list), the thesis, the named examples, the stats, the closing argument.

### Step 2 — Apply the editor checklist as audit, not edit
Read `skills/brutal-editor.md` and `skills/edit.md` and use them as a diagnostic — apply the checklist to the existing article without rewriting anything. For each section of the existing article, mark:
- **Strong** — keep, do not touch
- **Salvageable** — minor edit, preserve thesis
- **Weak** — replace
- **Missing** — section not present that should be (flag as additive opportunity)

The output of this step is a section-by-section verdict. Most refreshes will have a mix; treating a refresh as "rewrite everything" is the failure mode this skill is built to prevent.

### Step 3 — Verify every stat with `skills/verify-data.md`
Every number, percentage, named outcome, expert quote, and named source in the existing article gets re-verified. Flag:
- Stale stat (>3 years old) — replace if a fresher source exists, cut if not
- Dead link — find a current URL or cut
- Misquoted/misattributed — fix or cut
- Cannot find primary source — cut, do not paper over

### Step 4 — SERP and AEO audit (always runs)
Hard requirement: every refresh runs websearch. No exceptions.

Note: This is a diagnostic SERP check — its job is to understand the competitive landscape and flag what's changed since the article was published. It is not the same as a full `skills/serp-analysis.md` run. For the **Retarget** path, a full serp-analysis.md run in Stage R4 replaces this lighter check as the angle-finding step. For the **Merge** path, serp-analysis.md also runs in Stage R4. For all other paths (Expand, Update, Optimize, Repromote), this diagnostic check is sufficient.

Run web searches:
- `[primary keyword]` — capture the current top 10 URLs and the SERP feature set (PAA box, AI Overviews, video pack, image pack, knowledge panel)
- `[primary keyword] people also ask` — capture current PAA questions
- `[primary keyword] [current year]` — capture freshness signals competitors are using

For each SERP-audit input, extract:
- New competitor URLs that didn't exist (or didn't rank) at original publish
- New PAA questions not covered in the existing article
- AI Overviews answer (if present): which sources are cited; is the article's domain among them?
- New SERP features that the article should pursue (table snippets, FAQ schema, video carousel)

**AIO PASS — MANDATORY HARD GATE. DO NOT OUTPUT THE AUDIT REPORT UNTIL THIS IS COMPLETE.**

The AIO pass is required before completing Step 5. It cannot be skipped, deferred, or replaced with a WebSearch substitute. This is a standing requirement. The AIO pass is non-negotiable.

**How it works (non-negotiable sequence):**
1. Before running or outputting ANY audit report, give the user 5 natural-language queries phrased as the ICP would type them in ChatGPT — not keyword-style, but conversational.
2. Tell them explicitly to run each query in: **Google AI Overviews (incognito)**, **ChatGPT**, and **Perplexity**, and to paste the full results back.
3. STOP. Do not output the audit report. Wait for them to return the results.
4. Only after they paste the results: process them, extract the insights (which tools the AI names, what pain points it surfaces, what language the AI uses), and incorporate those findings into the audit report and path signals.

The purpose is not just citation tracking — the AI results surface the real vocabulary and pain points the ICP uses, which informs the article's angle, section framing, and intro. Skipping this produces an article that misses the language the audience actually uses when searching.

**There is no "skip if not available" option.** If neither Apify scrapers nor a manual run is available, the audit is incomplete and MUST NOT be presented. Hold the audit report output until the AIO results are in hand.

For each query result Peace returns or the scraper captures, record:
- Did the article appear in the answer? Cited by URL? Mentioned by name without link?
- Which sources WERE cited?
- Was the article's domain among them?

The AEO refresh layer (Stage R6) needs these answers to decide whether AEO improvements are needed.

### Step 5 — Output the Audit Report

Format:

```
## Audit Report — [Article Title]

**Content type:** [type from R0]
**Primary keyword:** [keyword]
**Client:** [client or "own"]
**Last published:** [date if known]

### Section-by-section verdict
- H2 [name]: [Strong | Salvageable | Weak | Missing]
- ...

### Stat verification
- [stat or claim]: [Verified | Stale — replace | Dead link — fix | Cannot verify — cut]
- ...

### SERP audit
**Top 10 URLs (current):**
1. ...
**New competitors since publish:**
- ...
**Current PAA questions:**
- ...
**AI Overviews status:** [present + sources / not present]
**Article's AEO citation status:**
- ChatGPT: [cited / not cited / partial]
- Perplexity: [cited / not cited / partial]
- Google AI Overviews: [cited / not cited / partial]

### New SERP features to target
- [feature]: [why this matters for this article]

### Path signals (no recommendation — Peace decides)
For each path, note what the audit found that supports it (or "no signal" if the audit found nothing pointing this way). Do NOT pick a path. Do NOT rank them. Lay out the evidence so Peace can decide.

- **Expand:** [signals from audit, or "no signal"]
- **Update:** [signals, or "no signal"]
- **Optimize:** [signals, or "no signal"]
- **Retarget:** [signals, or "no signal"]
- **Merge:** [signals, or "no signal"]
- **Repromote:** [signals, or "no signal"]
- **Rewrite:** [signals, or "no signal"]
```

## Stage R2 — Refresh path decision (Peace decides — do NOT recommend)

Present all 7 paths neutrally with the audit findings. Do NOT lead with a recommended path. Do NOT pre-rank them. The audit report (Stage R1) already documented which signals support which paths — let Peace read those signals and pick.

| Path | When to choose | Downstream stages |
|---|---|---|
| **Expand** | Article is thin but ranking; needs depth in existing sections + 1–2 additive sections | Light research → outline (delta-only) → write (new sections) → edit |
| **Update** | Structure is solid; content has stale stats, deprecated tools, dead links, year references | verify-data → write (targeted lines) → edit |
| **Optimize** | Content is fine; on-page SEO/AEO is weak (poor H2 hierarchy, missing FAQ, no schema, weak meta) | Skip writing; on-page checklist + AEO checklist |
| **Retarget** | Article ranks for keywords ≠ original target; opportunity to realign | Light research → outline (intent shift) → write (intro + headers) → edit |
| **Merge** | Two or more pieces overlap; consolidate into one authoritative resource | research → outline (consolidated) → write → edit + redirect plan |
| **Repromote** | Content is comprehensive but undiscovered; no content change needed | No content change — internal link plan + distribution |
| **Rewrite** | Foundation is flawed (wrong intent from inception, wrong angle) | Full orchestrate flow with existing article as "what NOT to preserve" reference |

Present the question to Peace as:

> *"Audit complete. The path signals are in the audit report above. Which direction do you want to take?"*
>
> *"You can pick one of the 7 paths, combine them (e.g., 'Expand + Optimize'), or describe a custom direction in your own words."*

Wait for Peace's response. Do NOT proceed without an explicit choice.

### Accepting Peace's response

She might pick:
1. **One named path** ("Update") — proceed to Stage R3 with that path's downstream mapping
2. **A combination** ("Update + AEO layer only") — proceed with the union of the named paths' stages, plus any explicit additions
3. **A custom direction** ("Keep the structure, swap the framing in sections 2 and 4, add a new section 6 on AEO") — translate her words into a custom downstream sequence; confirm the translation before executing

If Peace's response is ambiguous, ask one targeted clarifying question. Do not guess.

If Peace asks "what would you do?" she's explicitly inviting a recommendation — only then state which path's signals were strongest in the audit and why. Default behavior is no recommendation.

## Stage R3 — Content-type modifier load

The path tells you what to do; the content type tells you how to do it for this specific article. Apply the modifier rules for the detected content type:

### Listicle
- Audit each list item against the current SERP — which competitors include items this article doesn't?
- Check for new entrants in the category, deprecated tools, pricing drift, ownership changes
- Prioritize the top 3–4 items for depth (engagement weight skews here)
- Verify methodology section exists; if missing, add one
- Honest cons per item — refresh adds these if missing
- Item ordering: confirm the logic still holds (best for X if Y) — re-rank if Y has shifted

### Comparison (X vs Y / X alternatives)
- Run `skills/feature-crawl.md` on the changed products only (don't re-crawl unchanged ones)
- Verify pricing tables against current product pages
- Check feature-parity drift — what has X added since publish? what has Y deprecated?
- Update tables with current dates ("as of [refresh date]")
- If a competitor named in the original has been acquired, sunset, or rebranded — note and update

### How-to / tutorial
- Verify each step still works in the current tool UI (run the tool if accessible)
- Flag dead screenshots — replace
- Check for tool deprecation (the named tool may not exist anymore)
- Confirm prerequisite info still accurate
- Note any new step that's been added to the tool's flow that should be reflected

### Thought leadership / opinion
- Generally evergreen — only refresh if the underlying premise became wrong
- If premise still holds: consider `Repromote` instead of content change
- If new developments warrant: postscript addendum at the end ("Update [date]: ...") rather than rewriting the body
- If premise is wrong: this is a `Rewrite` candidate

### Definitional / glossary
- Verify terminology still matches industry usage (industries shift terms — check current authority sources)
- Check referenced tools still exist
- Refresh cadence: 6–12 months is healthy; check the published date
- AEO is high-value here — definitional content is heavily extracted by AI Overviews and ChatGPT

### Statistics roundup
- Highest-priority refresh candidate by definition — data-driven content decays fastest
- Replace numbers outright (don't add caveats like "originally reported as X, now Y")
- Embed updated stats in body, not just metadata
- Cadence target: quarterly for active topics
- Re-verify every source URL; data sources move

### Hybrid
- Apply both modifier sets in sequence (listicle modifier on the list portion, definitional modifier on the definition portion, etc.)
- Note the dominant content type for the orchestration; use the hybrid modifier for the secondary

## Stage R4 — Execute refresh (route to downstream)

Run only the downstream stages the chosen path requires. Document what's being skipped.

### Path: Expand
1. Light research — `skills/research.md` Steps 2–4 (PAA mapping focused on the gaps the audit identified — skip Step 0 SERP analysis since the angle is already established by the existing article)
2. Outline — `skills/outline.md` in **delta mode**: only outline the new/expanded sections, not the entire article
3. Write — `skills/write.md` for the new sections only
4. Edit — full `skills/edit.md` pass on the new sections + a "transitions" pass on the boundaries between old and new

### Path: Update
1. Verify data — already done in audit; carry forward
2. Write — `skills/write.md` for targeted line replacements only. Do not rewrite paragraphs around the line. Do not rewrite sections.
3. Edit — light `skills/edit.md` pass on the changed lines only

### Path: Optimize
Skip writing entirely. Run:
1. **On-page SEO checklist:**
   - Title tag (under 60 chars, primary keyword early, compelling)
   - Meta description (under 155 chars, primary keyword, persuasive)
   - URL slug (lowercase, hyphens, primary keyword, concise)
   - H1 matches title concept
   - H2s are semantic (question-form or answer-first, not generic categories)
   - Internal link count and quality (8–12 outbound; relevant, not stuffed)
   - Image alt text on every image
   - Schema markup (Article + FAQ + HowTo where applicable)
2. **AEO on-page checklist** (see Stage R6)
3. Output the change list for Peace to apply via CMS — no draft rewrite

### Path: Retarget
1. **Run `skills/serp-analysis.md` on the new target keyword first.** The existing article's angle is being replaced — so a full SERP analysis runs as if this were a new article. The angle memo it produces becomes the brief for the retargeted piece. Wait for angle memo approval before proceeding.
2. Research — `skills/research.md` Steps 2–4 (PAA mapping for the new keyword, filtered through the approved angle memo)
3. Outline — `skills/outline.md` for intent shift: rewrite intro + restructure H2s to match new intent and approved angle
4. Write — `skills/write.md` for the intro and reframed H2 sections only; preserve body sections that work for both intents
5. Edit — full pass

### Path: Merge
1. **Run `skills/serp-analysis.md` on the primary keyword of the merged piece.** The merged article is effectively a new canonical resource — the angle, ICP, and underserved gap need to be established before consolidating. Wait for angle memo approval before researching.
2. Research — `skills/research.md` Steps 2–4 (PAA mapping and competitor gap analysis for the merged keyword, filtered through the approved angle memo)
3. Outline — `skills/outline.md` to design the consolidated structure (the union of the merged articles' best parts, organised around the approved angle)
4. Write — full draft of the consolidated piece
5. Edit — full pass
6. **Redirect plan** — list every URL being merged into the canonical, with the 301 destination

### Path: Repromote
Skip writing entirely. Run:
1. **Internal link audit** — find every page on the client domain that should link to this article but doesn't; produce an internal-link insertion list
2. **Distribution plan** — newsletter feature, LinkedIn post derived from the article, podcast / YouTube angle if the topic supports it
3. **Newsletter / social copy** — generate the assets that will drive new traffic
4. Output the plan for Peace's approval — no article changes

### Path: Rewrite
Hand off to `skills/orchestrate.md` for the full new-article pipeline. The existing article becomes a **negative reference**: read it to know what NOT to preserve. The audit's section-by-section verdict still informs which themes survived.

State explicitly: *"Refresh path is Rewrite. Routing to orchestrate.md as a new article. Existing article preserved at [path] as negative reference."*

## Stage R5 — Preservation enforcement

For every path EXCEPT Rewrite and Merge, run this pre-publish checklist:

- [ ] **URL preserved** (no slug change unless retargeting requires it)
- [ ] **Title H1 substantially preserved** (small optimization OK; full rewrite forfeits SEO equity)
- [ ] **Internal linking structure intact** — anchor-text patterns matching the original where the section is preserved
- [ ] **Inbound links won't break** — no section deletion that was a known link target without a redirect
- [ ] **Visible publication date updated** to refresh date
- [ ] **Original publication date archived** in metadata (do not erase publish history)
- [ ] **Meta description updated** to reflect refreshed content
- [ ] **Schema markup updated** (Article publisher date, dateModified)
- [ ] **No empty sections** — if a section was cut, ensure outbound internal links from earlier in the article aren't pointing into the removed anchor

## Stage R6 — AEO refresh layer (when applicable)

Apply this layer when:
- The article was previously cited by ChatGPT/Perplexity/AI Overviews and citation has degraded
- The article targets a keyword where AI search now drives meaningful query volume
- The client cares about AI citation visibility (most clients do, especially SEO and B2B SaaS clients)

The AEO citation-ready checklist:
- [ ] **Current-year statistics embedded in body** (not just metadata) — AI systems detect and penalize cosmetic date updates
- [ ] **Sections sized 120–180 words** with clear hierarchy — AI extractors prefer this length
- [ ] **Comparison tables** where relevant (highly extractable)
- [ ] **FAQ blocks** with question-form H3s and answer-first body
- [ ] **Standalone-quotable sentences** per section — sentence 1 of each section answers the section's implicit question
- [ ] **HowTo schema** for any step-by-step content (1.7x citation lift per [Ziptie Dev source](https://ziptie.dev/blog/content-refresh-strategy-for-ai-citations/))
- [ ] **Author credentials** visible (E-E-A-T signal)

Cadence guidance for AEO maintenance (forward-looking):
- Product / feature pages: monthly
- Data-heavy guides: quarterly
- Evergreen / definitional: every 6 months
- Thought leadership: only if premise shifts

## Stage R7 — Standard finishing

Run for every path except Repromote and Optimize (those paths don't change the article body, so there's no draft to edit):

1. **Final edit pass** — `skills/brutal-editor.md` against the refreshed article in full. The two-pass system applies: first pass before user review, second pass after Peace's feedback.
2. **Verify-data on any new claims** — `skills/verify-data.md` on every new stat, named outcome, or quote added during refresh
3. **Internal links re-check** — re-read the final article, identify 8–12 internal-link opportunities, output anchor text + target description (do not invent URLs; flag `[FIND LINK: description]`)
4. **Meta update** — meta description (≤155 chars), URL slug (preserve unless Retarget), title tag (preserve substantially)
5. **Publish date logic** — visible date = refresh date; preserve original published_date in metadata; update dateModified in schema

## Output to Peace

Final delivery:
- Refreshed article (full text)
- Audit report (the R1 output)
- Path taken + reason
- Preservation checklist confirmation
- Internal link suggestions for verification
- Meta and slug recommendations
- Any [VERIFY:] flags remaining

## Refresh principles

These are non-negotiable:

> **Don't do a complete overhaul.** If something in the original article works, keep it or improve it slightly. Only rewrite/add what genuinely needs updating. The original article's structure and thesis are usually worth preserving. (Lines 85–89)

> **Refresh intros must meet search intent from the first paragraph.** Don't open with a clever reframe if the reader landed on the page to understand something specific. The intro should signal immediately that the article is going to answer what they came for — then earn the read with the hook. (Lines 135–139)

If a refresh draft violates either principle, send it back through `skills/edit.md` for a targeted fix — surgical edit, not regenerate.

## Sources cited in this skill's design

- Animalz — [The Six Refresh Categories](https://www.animalz.co/blog/content-refresh)
- Airops — [Refresh vs Rewrite vs Redirect](https://www.airops.com/blog/refresh-vs-rewrite-vs-redirect)
- Clearscope — [Content Audit in 5 Steps](https://www.clearscope.io/blog/how-to-do-a-content-audit)
- Ziptie Dev — [Content Refresh for AI Citations](https://ziptie.dev/blog/content-refresh-strategy-for-ai-citations/)
- Minuttia — [Content Update vs Rewrite](https://minuttia.com/content-update-vs-content-rewrite-differences-examples/)
