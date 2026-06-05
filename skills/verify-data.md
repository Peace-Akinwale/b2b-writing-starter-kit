# Data and Claim Verification

Run this during the research phase — not after the draft. Every claim you intend to use is verified and corrected **before writing starts**. Nothing unverified reaches the outline or the draft.

This is the protection that holds even when a later pass is skipped. The post-draft review-gate is a backstop, not the primary catch: drafts sometimes go straight from writing to the client, so a claim that isn't verified here can ship wrong. Verify at the point the claim enters research, and the error never makes it into prose.

## When to run

- During research, the moment a usable claim appears. Verify it immediately. Do not carry an unverified claim into the outline or draft.
- This is a **mandatory gate** (orchestrate Stage 1.6): research is not "done" until every claim slated for use is verified and the fact sheet is complete.

## What counts as a claim to verify

Verify every instance of these — the categories that have produced client-flagged errors:

- **Competitor / product capability claims** — what a tool does or does not do. This includes every "Competitor X can't / doesn't / lacks / only does Y" statement. These are the highest-risk claims (see Bidirectional check).
- **Product, feature, and plan names** — current vs renamed or deprecated (e.g. a legacy product name that's been retired).
- **Statistics and numbers** — any figure, especially in the intro or conclusion, or any number used as proof of an argument.
- **Direct quotes and case-study details** — exact wording, who said it, and the real context the number/quote sits in.
- **Pricing and plan gates** — what a tier costs and what it includes.
- **Comparative qualifiers** — "more X than", "the most", "better at", "not as robust as" (see Comparative rule).

## Claim priority — verify in this order

Not all claims carry equal weight. Allocate verification effort by impact:

**High priority — verify before anything else:**
- Any "competitor can't / doesn't / lacks Y" claim (the most embarrassing if wrong)
- Statistics cited as proof of a major argument, and any number in the intro or conclusion
- Product, feature, or plan names
- Claims attributed to a named person or company
- Any claim that could embarrass the client if wrong

**Medium priority — verify before the draft:**
- Supporting capability claims and stats that strengthen a section
- Industry benchmarks used for context
- Named company examples and their outcomes

**Low priority — verify before publish:**
- Widely known facts used for orientation
- Contextual data that isn't load-bearing to the argument

High-priority claims are non-negotiable. Medium and low can be flagged `[VERIFY BEFORE PUBLISH]` only if time is short — but a capability or name claim is never low priority.

---

## Source selection — by claim type

Choosing the right source matters as much as whether you check. Vendor help/docs are correct for some claims and the wrong source for others:

- **Capability / how-a-feature-works** → the vendor's own **help or docs subdomain first** (`help.[domain]`, `docs.[domain]`). Marketing pages describe features aspirationally; help/docs pages describe how they actually behave.
- **Naming / deprecation / recency** → **changelog, release notes, or independent corroboration.** Vendor docs lag reality — a help center often still documents a renamed or retired product, so a single vendor page is not sufficient for a "current name" claim.
- **Comparative / quality qualifier** → **independent sources** (review sites, analysts) or both products' own docs read side by side. No single vendor page can ground a comparison. If the comparison can't be independently supported, it is Unverifiable — soften it to what you can prove, or cut it.
- **Statistics** → the **original publisher** (the institution, platform, or company that ran the research), not a blog citing it.

## For each claim found during research

1. **Fetch the live page.** Use the `fetch_live` tool when it's available — it retrieves the current page with no cache and renders JavaScript. Until it's installed, use WebSearch + WebFetch, knowing WebFetch may return a cached or non-JS version. **Never verify a claim from memory.**
2. **Find the exact passage** that supports or refutes the claim, and pull the **verbatim quote**.
3. **Assign the verdict** (below).
4. **Check recency** — reject stats older than 3 years from today; for product facts, confirm the page is current (watch for deprecated names).
5. **Note caveats** — sample size, geography, methodology, the plan tier a feature sits in, what the number actually measures.

## Bidirectional check — for "can't / doesn't / lacks" claims

Absence of a mention is not proof of absence. Before a "Competitor X doesn't do Y" claim is allowed to stand:

- **Positively search** the vendor's docs domain for the capability term and its synonyms.
- **Confirm the relevant page was retrieved in full**, not truncated. If the page was truncated, or the term wasn't searched, the claim is **Unverifiable** — not Confirmed.
- Mark such a claim **Confirmed only** when a full read *and* a domain search both come up empty.

This is the exact trap behind the "Planview lacks integration" error — the capability existed; it just wasn't on the page that was read.

## Verdict — every claim gets one

- **Confirmed** — a verbatim quote from the live source supports the claim as written. Store the quote + link.
- **Corrected** — the source contradicts the claim. Rewrite the fact to match what the source actually says. Store the corrected wording + quote + link.
- **Unverifiable** — no supporting quote found, the source is unreachable, it's a comparative qualifier with no independent grounding, or it's an absence claim confirmed only by a truncated page. **Unverifiable claims do not enter the draft** — cut them or replace with a verified alternative.

Two hard rules: **no verbatim quote → not Confirmed**, and **never fill in a missing fact from memory when a fetch fails.** A wrong claim that ships with a real-looking source link is worse than no claim at all.

## What makes a valid source

- The original research publisher, or the vendor's own help/docs/changelog for product facts (not a blog paraphrasing either)
- The specific URL where the claim is supported
- Current — published within the last 3 years for stats; the live, current page for product facts
- The supporting passage is actually in the source, quotable verbatim — not inferred or paraphrased by whoever cited it

## What to do when a source fails

- **Can't find support:** mark `[UNVERIFIED — remove or replace]` and find a verified alternative.
- **Behind a paywall/login:** use the closest authoritative public-access source and note it; do not fetch authenticated pages.
- **Older than 3 years (stats):** find a more recent equivalent or cut it.
- **Source says something different than the claim implies:** correct the framing (Corrected verdict) or cut it.
- **Page won't load / blocked (e.g. HTTP 403):** try to bypass before giving up — a help/docs page is often the authoritative source and worth the effort. Tactics: (1) for Zendesk-hosted help centers (`help.[domain]`) that 403, fetch the article JSON via the Zendesk API: `help.[domain]/api/v2/help_center/en-us/articles/{article_id}.json` (the article HTML is in `.article.body`); (2) retry with a browser User-Agent via the `fetch_live` tool or an httpx script; (3) escalate to a headless browser (Playwright). Only after these fail, mark Unverifiable. Never substitute memory, and never fall back to the vaguer marketing page as if it were authoritative.

## Output — the verified fact sheet

Research produces a **fact sheet**: every claim you intend to use, each with its verdict, the verbatim source quote, the corrected wording where needed, and the inline link ready to embed. The writer draws **only** from this sheet — Confirmed and Corrected facts, never Unverifiable ones.

For a **stat**, the row is a ready-to-embed sentence with the link inline:

> According to [WordStream's 2025 Google Ads Benchmarks](https://www.wordstream.com/blog/2025-google-ads-benchmarks), the average Google Search CTR across industries is 6.66% — though this covers both Google and Microsoft Ads accounts in the US, and varies widely by industry.

For a **capability / name / comparative** claim, the row carries:
- **Claim (as it will appear):** the wording planned for the draft
- **Verdict:** Confirmed / Corrected / Unverifiable
- **Source says (verbatim):** the exact passage that supports or corrects it
- **Source:** the URL (help/docs/changelog/independent) + whether it's vendor or independent
- **Caveat:** plan tier, date, scope — anything that qualifies the claim

## In the draft

Only Confirmed and Corrected facts appear in the article, and every one carries its source as an **inline hyperlink at point of use** — not a footnote, not a source list at the bottom, not "according to WordStream."

**Wrong:** "The average CTR is 6.66% (WordStream, 2025)."
**Right:** "The average CTR across Google Ads industries is [6.66%](https://www.wordstream.com/blog/2025-google-ads-benchmarks) — though legal services and home improvement run significantly higher."

The link wraps the claim or the source name inline so the reader (and editor) can click through immediately.
