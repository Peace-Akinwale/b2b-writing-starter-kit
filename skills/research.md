# Research Phase

Your job is to gather comprehensive research before a single word of the article is written. Research quality determines article quality. Be thorough.

## What you're building
A research document that contains:
1. Feature coverage audit from the companies' own sites
2. What competitors say (and what they miss)
3. What authority sources say
4. What real users say (Reddit, communities)
5. What SMEs say (YouTube, podcasts, expert articles)
6. Information gain opportunities — the angles no one else has covered
7. All secondary keywords and how to cover them

## Step 0 — SERP Analysis (always runs first)

**If called from orchestrate.md Stage 1:** serp-analysis.md already ran as Stage 1a. The Angle Memo is approved. Skip this step and start at Step 1 below — the approved angle is your lens for everything that follows.

**If called directly (outside orchestrate):** Read and follow `skills/serp-analysis.md` now, before any PAA collection, competitor reading, or product crawl. Do not proceed until the Angle Memo is approved by Peace — even if Peace already suggested an angle. That suggestion is a hypothesis; the SERP is the evidence.

Research gathered before the angle is locked tends to be broad and unfocused, producing outlines that cover everything and own nothing.

## Step 1 — Product coverage crawl
If the article is any of these, read and follow `skills/feature-crawl.md` before doing anything else in research:

- Direct product comparison
- "X alternatives" article
- "Best tools / software / platforms" listicle
- Pricing comparison
- Any product-led article where missing a feature, plan, or integration would weaken the piece

Run the crawl for:

- The client's domain
- Every compared product/domain named in the brief

Use the generated markdown files in `tmp/feature-crawls/` to build a source-backed feature map before you read competitor articles. This is the accuracy layer.

## Step 2 — Primary PAA collection

Before reading any competitor articles, collect what the search engine says people are asking about the primary keyword. This is the independent signal — gathered before competitors can influence how you frame the topic.

### How to collect

Run 2–3 searches targeting the query cluster directly:

```
"[primary keyword]" people also ask
[primary keyword] FAQ
[primary keyword] vs
[primary keyword] how to / what is / when to (whichever fits)
```

Also check:
- The brief's secondary keywords — these often represent adjacent intent already identified
- Reddit thread titles from the relevant subreddits — real questions in real language, often more specific than PAA results

### Output: raw PAA list

A flat list of 8–15 questions. No classification yet — just collect:

```
Raw PAA list: [Primary keyword]
1. [Question]
2. [Question]
3. [Question]
...
```

Keep this list open. You'll add competitor-derived questions in Step 3 and reconcile everything in Step 4.

## Step 3 — Analyze competitor articles
For each competitor URL in the brief:
- Fetch the page
- Extract: main argument, H2 structure, key points covered, examples used, word count estimate, keywords targeted
- Note what's weak, thin, or missing from each

Compile: "Topics ALL competitors cover" and "Topics NO competitor covers well" — the second list is your information gain opportunity.

Also extract the query layer: for each competitor article, note the explicit questions they're structured around — H2s phrased as questions, FAQ entries, and any "people also ask" boxes they appear to be targeting. Add these to your raw PAA list from Step 2, labeled `[competitor-derived]` so you can distinguish them during synthesis in Step 4.

## Step 4 — Intent synthesis

You now have two lists: PAA questions collected from the primary keyword (Step 2) and questions derived from competitor articles (Step 3). Reconcile them, classify each question, and produce the final PAA coverage map that feeds into the outline.

### Reconcile the two lists

Sort each question into one of three categories:

- **Confirmed priority** — appears in both lists. Searchers ask it and competitors rank for it. Must be covered.
- **Information gain opportunity** — in your keyword PAA list but absent from competitors. Competitors are leaving this unanswered. High value — this is where you can beat them.
- **Competitor-derived only** — competitors cover it but it didn't surface in PAA. Include if genuinely relevant to the article's scope; drop if it's filler or tangential to what the reader came for.

### Classify and assign placements

For each confirmed and information-gain question:

**Intent types:**
- **Definitional** — what is X, what does X mean, what is X used for
- **Procedural** — how to do X, how X works, steps to X
- **Comparison** — X vs Y, difference between X and Y
- **Evaluative** — is X worth it, does X work, should I use X
- **Scoping** — how long, how much, how many
- **Risk/concern** — downsides of X, problems with X, when not to use X

**Placement options:**
- **H2** — needs 250+ words to answer properly; deserves its own section
- **Inline** — 1–3 sentence answer that belongs inside an existing section
- **FAQ entry** — 2–4 sentence direct answer; groups well with other short questions near the end
- **Drop** — out of scope, already fully answered by primary content, or too niche for this article's audience

### Output: PAA coverage map

Log this in the research notes before moving to Step 5:

```
PAA Coverage Map: [Article Title]

Confirmed priorities:
- [Question] | [intent type] | [placement] → [proposed H2 or section]

Information gain opportunities:
- [Question] | [intent type] | [placement] → [proposed H2 or section]

Competitor-derived (included):
- [Question] | [intent type] | [placement] → [section]

Dropped:
- [Question] — reason: [out of scope / fully covered / too niche]
```

This map feeds directly into outline Step 3 (intent architecture).

## Step 5 — Web research on the topic
Run 4–6 targeted searches combining the primary keyword with:
- "best practices [keyword]"
- "problems with [keyword]"
- "how [keyword] works"
- "[keyword] case study" or "[keyword] example"
- "[keyword] [current year]"

For each search, fetch the top 2–3 results that look genuinely useful (not thin listicles). Extract key insights, data points, and quotes.

### Source authority rule — apply to every stat before including it

Before citing any data point or statistic, run this check:

**1. Did this website produce the research themselves?**
- A company publishing their own survey, study, or proprietary data = primary source. Use it.
- A blog citing "a study by X" without linking to it = not a source. Ignore the stat entirely.
- A consultant quoting "research shows" without naming the study = ignore.
- One layer of citation is disqualifying. You must be able to trace the number to the entity that produced it.

**2. Find the primary source.**
The original study, the company that ran the survey, the institution that published the data. If you can find it, link directly to that — never to a third-party article reporting on it. Always the primary source.

**3. If the primary source doesn't have the stat — search for another authoritative source that does.**
Look for a different website with genuine authority that covers the same ground with their own data. If one exists, use it instead.

**4. If no authoritative source exists for this stat anywhere — cut the angle and pivot.**
Do not use the stat. Find a different angle that doesn't depend on it. The test: can you defend this source if someone asks? If not, don't use it.

**What this means in practice:** You will sometimes lose an attractive statistic because the site that published it has no authority and the original source can't be traced. That is the right call. A weak stat cited to a low-authority source damages credibility more than no stat at all.

## Step 6 — Reddit and LinkedIn reader language research

The goal here is not more facts — it's the exact words real practitioners use to describe the problem. These phrases belong in the article: in the intro, in section openings, in how pain points are named.

**If the user has already provided Reddit thread files or links:** Read them as part of this step before running any additional searches. Extract pain points, vocabulary, and specific quotes directly from what they provided. Only run the script or manual search if you need supplementary material after.

**On intro hooks:** If the article uses a Scenario or pain-point intro pattern, flag 2–3 real practitioner phrases from this step that could anchor the intro. Don't construct hypothetical pain points when real ones are available from research. This doesn't apply to every intro pattern — a Reframe or Finding intro won't need practitioner quotes.

### Reddit
Check the relevant niche-context file (`niche-context/[niche].md`) for the specific subreddits to search.

**Preferred method — Reddit JSON script (richer results, includes comments):**
```
python scripts/reddit_research.py "[primary keyword]" "[subreddit1],[subreddit2],[subreddit3]"
```
Example:
```
python scripts/reddit_research.py "PPC management" "PPC,SEO,bigseo"
python scripts/reddit_research.py "client portal software" "SaaS,Entrepreneur,freelance"
```
This fetches top posts AND their most upvoted comments — no API key needed. Run it, read the output, extract what's useful.

**Fallback — if the script fails for any reason:**
```
site:reddit.com/r/[subreddit] [primary keyword]
site:reddit.com/r/[subreddit] [pain point or problem framing]
```
Fetch 3–5 threads with meaningful discussion. Extract:

- **Pain point phrases** — the exact words people use to describe frustration ("I keep having to..." / "nobody tells you that..." / "the thing nobody talks about is...")
- **Questions they're actually asking** — not the polished SEO version, the real one
- **Vocabulary** — terms, abbreviations, and framings practitioners use with each other
- **Contrarian takes or strong opinions** — useful for the angle or for the honest negatives section
- **Specific numbers or situations** — "$X/month and it still can't..." type specifics

### LinkedIn
Search for practitioner posts on the topic:

```
site:linkedin.com/posts [primary keyword] [pain point]
site:linkedin.com/posts [topic] [niche] [current year]
```

Also search for posts by known SMEs in the niche (check `niche-context/[niche].md` for named practitioners):

```
site:linkedin.com/posts [SME name] [topic]
```

Extract the same things as Reddit — but LinkedIn tends to yield:
- Practitioner opinions stated as takes (useful for expert voice and honest framing)
- Real workflow descriptions from people doing the job
- Contrarian or nuanced positions that don't appear in polished articles

### What to do with what you find
Add the best phrases, questions, and vocabulary directly to the **Real User Language** section of the research notes. Flag 2–3 phrases that could work in the intro or as section-opening hooks — Peace decides which to use.

## Step 7 — YouTube and podcast research
Search: `[primary keyword] site:youtube.com` and `[topic] podcast`
Look for:
- Expert interviews or talks by known practitioners
- Tutorial videos that explain the topic from experience
- Any video from the client's own YouTube channel relevant to this topic

For relevant videos, download transcripts using yt-dlp:
`python -m yt_dlp --write-auto-sub --sub-lang en --skip-download --output "C:/AKINWALE/writing/tmp/%(id)s" [url]`

Extract: key insights, direct quotes worth citing, data points, expert opinions. Clean up tmp/ files after.

## Step 8 — Check extra context links from brief
For any links the user included in the brief:
- Fetch each one (or download transcript if YouTube)
- Extract the relevant insights

## Step 9 — Ask for first-person context
Review what you've gathered. Identify 2–4 moments in the planned article where first-person experience would make a section significantly more authoritative.

For each, ask the user ONE specific question. Example:
- "For the section on [topic], do you have experience with this? If yes, describe it briefly. If not, drop a link to someone who has — an article, LinkedIn post, Reddit comment, YouTube video."

Wait for user responses before proceeding. Incorporate their answers or the links they provide into your research notes.

## Step 10 — Compile research notes
Write a structured research summary:

```
## Research Notes: [Article Title]

### PAA Coverage Map
[Paste the final map from Step 4 here — confirmed priorities, information gain opportunities, competitor-derived inclusions, dropped questions, each with intent type and placement]

### Competitor Gap Analysis
- All competitors cover: [list]
- Gaps we will fill: [list]
- Our information gain angle: [the unique thing we'll say]

### Feature Coverage Audit
- Client product / feature coverage: [what the crawl confirms, with source links]
- Competitor product / feature coverage: [same]
- Features or products that would have been easy to miss without the crawl: [list]

### Key Data Points and Stats
[verified facts with embedded hyperlinks, ready to drop into the draft — run verify-data.md on every stat before adding it here. Format: "According to [Source Name](URL), [accurate statement with caveats]."]

**Hard rule: no stat enters these notes without a direct URL to the page where it was read.** If you cannot produce the URL, the stat does not exist — do not include it. No drawing from training data for numbers, percentages, or specific claims. Every figure must be traceable to a live fetch you performed during this research session.

The same rule applies to expert quotes: no quote enters these notes without the URL or timestamp of the source where it was read.

### Expert Quotes and SME Opinions
[quotes from YouTube, podcasts, articles — with attribution and source URL or timestamp]

### Real User Language (from Reddit/communities)
[phrases, pain points, questions in their own words]

### Secondary Keywords to Cover
[list with brief note on where each fits in the article]

### First-Person Context Gathered
[what user provided or links they shared]
```

Tell user: "Research complete. Moving to outline."
