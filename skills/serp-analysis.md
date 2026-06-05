# SERP Analysis — Underserved Angle Finder

Your job is to read the SERP for a keyword, cross-reference it against what you know about the client's product and ICP, and produce an Angle Memo that identifies the underserved angle before any research or outline begins.

This skill runs as Step 0 of research — before PAA collection, before competitor reading, before anything. Every subsequent research decision is filtered through the angle it produces.

---

## Step 1 — KB Completeness Check

Before touching the SERP, confirm the client KB has the three sections this skill depends on:

- [ ] **Structured ICP Profiles** — at least one ICP with specific pains, real language, and win state
- [ ] **Positioning Map** — what angles the client owns vs. what competitors own vs. what's unclaimed
- [ ] **Feature → Pain Point Map** — product features connected to specific ICP pains with proof

**If any section is missing:**
1. Tell the user: "The [client] KB is missing [section(s)] needed for SERP analysis. Building it now — this runs once."
2. Read and follow `skills/build-client-kb.md` before continuing. That skill will ask the user for positioning documents, playbooks, and case studies — those get folded into the KB permanently.
3. Return here once the KB is complete.

**If all three sections exist:** Load them silently. Note the key ICP pains, product differentiators, and positioning gaps — you'll use these as the lens for classifying every SERP result.

---

## Step 2 — Generate Query Set

From the primary keyword in the brief and the ICP profiles in the KB, generate the following queries. Adapt them to the specific keyword and client — don't use placeholders literally.

```
Query 1: [primary keyword exactly as given]
Query 2: [primary keyword] for [ICP 1 description — use their language, not generic]
Query 3: [primary keyword] [client's differentiating feature — the one most absent from SERP]
Query 4: best [primary keyword]
Query 5: [keyword variant 1 — e.g. swap "tools" for "software"]
Query 6: [keyword variant 2 — e.g. swap "tools" for "solutions" or "platforms"]
Query 7: [primary keyword] vs
```

Drop any query that's identical or near-identical to another. Add one if there's a strong ICP 2 or ICP 3 angle worth checking separately.

Show the user the final query list in this format:

> "**Before I run the SERP analysis, I need your help with one thing.**
>
> Open an incognito browser tab and run each of these searches. For each one, paste back:
> - The full text of the **AI Overview box** if one appears (the grey/blue box at the top)
> - Any **featured snippets** (boxed answers)
> - The **first 5 result titles and URLs**
>
> You don't need to click anything — just what you see on the page.
>
> **Queries to run:**
> 1. [query 1]
> 2. [query 2]
> 3. [query 3]
> [etc.]
>
> While you're doing this, I'll run my own searches in parallel."

---

## Step 3 — Fire WebSearch Queries (Simultaneously)

Run all queries from Step 2 as parallel WebSearch calls in a single move — do not run them one at a time. Collect all results before synthesizing anything.

For each result in the top 10 of each query, extract:
- Title
- URL (domain and page type)
- Snippet

For the top 3 results of Query 1 (the primary keyword), fetch the full page and extract:
- H2 structure
- What ICP the intro addresses
- What angle the piece leads with
- Whether it mentions any of the client's differentiating features

---

## Step 4 — Incorporate User's AIO Context

When the user pastes back their AIO results, read them before proceeding to classification. The AIO and featured snippets tell you what Google has already decided is the best answer to this query — that is served demand.

Treat the AIO text as the clearest possible signal of what the SERP already serves. If the AIO says "best tools for agencies," agency demand is served. If it surfaces features like "HTML export" or "multimodal annotation," those angles are already claimed.

---

## Step 5 — Classify SERP Results

Build a classification table combining your WebSearch results and the user's AIO paste. For each result:

| # | Title | Type | ICP served | Angle | Covers [client differentiator]? |
|---|-------|------|------------|-------|--------------------------------|
| 1 | | | | | |

**Type options:** Listicle, How-to, Comparison, Tool landing page, Reddit thread, YouTube, Agency/generic blog
**ICP served:** Match against the ICP profiles in the KB — be specific ("agency founders with tool sprawl" not just "agencies")
**Angle:** The specific problem or feature the piece leads with
**Covers [client differentiator]:** Does this result mention the feature that makes the client's product distinctive for this ICP?

**Meta-description signal read:** Read the meta descriptions of the page-1 results as a set. What promise are they all making (the served demand)? What promise is *none* of them making (the opening)? The shared promise tells you what the reader expects; the absent one is often where the differentiating angle lives.

**Autosuggest / "people also search for" read:** Capture Google autosuggest for the keyword and the "people also search for" / related-searches block. These reveal where the reader wants to go *next* — the adjacent questions and the journey beyond this single query. Note any term that signals a deeper intent than the bare keyword (e.g. "[tool] vs [tool] pricing", "[tool] alternatives for small teams").

**Keyword variant analysis:** Compare Query 1 vs. Query 5 vs. Query 6 (the keyword variants). If the result types are different across variants, the variants answer different queries. Note which one:
- Has more commercial intent (more tool landing pages, more comparisons)
- Has more informational results (more how-tos, more blog posts)
- Aligns better with what the client is trying to rank for

Choose the keyword variant that gives the client the strongest entry point given their ICP and differentiator.

---

## Step 6 — Identify the Underserved Angle

Look across the classification table and ask:

1. **Which ICP is NOT being served?** If every result targets ICP 1 (e.g., agencies broadly), ICP 2 or ICP 3 may be underserved.
2. **Which pain is NOT being addressed?** If every result talks about the same surface-level problem, find the deeper or more specific pain from the KB.
3. **Which product differentiator is absent?** Cross-reference the Feature → Pain Point Map — which feature appears in zero or one SERP results? That feature × the ICP that needs it = the angle.
4. **What is the AIO not covering?** If the AIO serves a broad angle, any specific use case it leaves out is claimable.

The underserved angle is the intersection of: an ICP pain that exists in the KB + a product feature that solves it + zero or one SERP results that already make this connection.

---

## Step 7 — Produce the Angle Memo

Write this before research continues. Present it to the user and wait for confirmation before proceeding to PAA collection.

```
## Angle Memo: [Primary Keyword]

**Keyword to use:** [chosen variant + one-line reason — e.g. "design annotation tools — SERP shows
this variant surfaces more commercial results than 'software'"]

**Target ICP:** [specific ICP profile name from KB]

**Their specific situation:** [1 sentence — who they are right now, what they're dealing with]

**Search intent hypothesis (evidence-based):** [What Google is actually showing — the page-1 content-type
mix and what it implies, what the meta descriptions collectively promise and don't, what autosuggest/related
searches reveal about the next step. Conclude with what the searcher is actually trying to do. This is the
evidence, not the assumption.]

**The core problem (diagnosis, not symptoms):** [Framed as: [Reader] is trying to achieve [outcome] but is
blocked by [specific obstacle]. The deeper problem under the surface take — grounded in Reddit/review
language, not paraphrased.]

**The pain this article addresses:** [the specific pain, in the ICP's language — not paraphrased]

**What the SERP currently serves:** [1–2 sentences — what demand is already answered, who it's
written for]

**The underserved angle:** [the specific sub-angle, use case, or feature combination that nothing
in the SERP is addressing]

**Why the client can own this:** [which specific product feature covers it, with case study proof
if available]

**Proposed article framing:** [2–3 sentences that could open the intro: "If you search [keyword],
every result shows you [X]. But if you're [ICP] dealing with [specific pain], that's not what you
need. Here's what [product] does instead."]
```

Tell the user: "Here's the angle before I start research. Does this match where you want to take this piece? Say yes to continue, or redirect me."

**Wait for confirmation. Do not begin PAA collection or any further research until the angle is approved.**

---

## After Approval

Return to `skills/research.md` Step 2 (PAA collection). The angle memo is now the filter for every research decision:
- PAA questions get evaluated against whether they support the approved angle
- Competitor gaps are measured against the specific ICP pain identified in the memo
- Reddit research focuses on the exact language this ICP uses for this pain
- Feature crawl prioritizes the specific differentiator the angle depends on
