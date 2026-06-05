# Universal Edit Pass

A deep, sentence-level edit pass that works for any client, any niche, any writer. Run it on any draft — comparison article, how-to, listicle, thought leadership, product-led B2B piece. It catches the patterns that make writing read as AI-generated, then rebuilds the prose to sound like a practitioner who has done the work.

This is the deepest line-and-structure pass in the system. `edit.md` runs the standard checklist; this pass goes further on sentence craft and AI-tell detection. Run it when a draft needs to be genuinely excellent, not merely clean.

**The word and phrase kill list is not restated here.** It lives in `style-guides/voice-rules.md` § Layer 1 (one source for every client and every pass). This pass adds detection examples, fix patterns, and the priority order for applying them. Load voice-rules before running.

## How to run this

Three passes, always in this order. Never front-load the analysis.

1. **Pass 1 — Sentence level.** Fix every AI tell and craft failure before touching structure.
2. **Pass 2 — Structure and content strategy.** Apply the structural requirements.
3. **Pass 3 — Production.** Links, formatting, locale, CTAs, the final quality gate.

Fix everything you can silently. Present the edited draft first, the changelog after. Surface only what needs the writer's judgment: invented numbers with no source, structural rewrites that change meaning, missing first-hand examples only the writer has.

---

## Pass 1 — Sentence-level fixes

These run first because rewriting sentences inside a broken structure is wasted effort — but a clean structure built from AI-tell sentences still reads as AI. Both matter; sentences come first because they are where the tells live.

### Rule 1 — Subject and verb early: make meaning at the start

Subject and verb belong at or near the beginning of a sentence. Subordinate elements follow. The reader should not have to hold a chain of modifiers in memory before the sentence delivers its point.

Test: read the sentence to its midpoint. Has the reader already learned what it is doing? If not, rewrite.

- Catch: "Managing accounts with different billing models and delivery expectations is a challenge that requires a dedicated system." (subject buried, verb at the tail)
- Fix: "Tracking accounts with different billing models takes a dedicated system. Without one, delivery gets inconsistent."

- Catch: "The kind of feedback loop that prevents scope creep is often informal." (key point buried)
- Fix: "Informal feedback loops are where scope creep starts."

Note: sentences can and should start with "And," "But," "Because," or "Like" when it improves flow. Chicago, AP, Merriam-Webster, and Fowler's all confirm this is standard English. Don't overuse any single opener.

### Rule 2 — Passive construction: name the actor

Name who acts. Name the mechanism. Passive voice is acceptable only when the actor is genuinely irrelevant or unknown. When the actor matters, passive hides what actually happens and replaces a specific workflow with a vague gesture at a process.

- Catch: "Requests can be submitted through the portal."
- Fix: "Clients submit requests through the intake form, so you get a complete brief without a follow-up email."

- Catch: "Billing is handled automatically."
- Fix: "The system charges the client on each billing date, so you stop chasing anyone for money."

The fix should end on the consequence for the reader, in second person where it fits. Geography ("in the portal") and calendar events ("when it renews") are weak endings. What the reader no longer has to do is the strong ending.

How to spot passive: look for "is/are/was/were + past participle." But a participial phrase opening a sentence is not passive — "Coupled with your other efforts, this builds momentum" is active. Know the difference before fixing.

### Rule 2b — Intransitive trigger: name what causes the action

When a process needs an actor or a system to trigger it, don't write as if it happens on its own.

- Catch: "When a subscription renews..." — who renews it? Say the system does, on a schedule.
- Catch: "When a payment fails..." — the processor declines the charge; say that.
- Catch: "When a request is submitted..." — the client submits it; say that.

Fix: name the system or person doing the triggering.

### Rule 3 — Sentence length: two registers, never mush

Standard sentences run 15–20 words: conversational, complete thoughts. Short sentences run 5–7 words minimum: used for emphasis or a rhythm shift, not as stacked fragments.

- Wrong rhythm (3-word fragments stacked): "No revenue predictability. No repeatable system."
- Right rhythm (short, complete): "Revenue was unpredictable. No system held it together."
- Or fold into a standard sentence: "Before they switched, the team had no predictable revenue and no repeatable way to manage delivery."

Comprehension stays above 90% around a 14-word average and drops sharply past 20. This holds regardless of how smart the audience is — smart readers prefer simple writing because it is faster. The main causes of bloat: nominalizations ("the management of requests" → "managing requests"), stacked clauses, over-qualification, compound prepositional phrases.

### Rule 4 — Two items, or four-plus. Never a reflexive three.

Three items in parallel is the single most consistent AI signal in B2B prose. Use two, or use four or more with varied structure. A genuinely necessary triplet is fine — one well-placed one per page. Beyond that, break it.

- Catch: "requests, billing, and communication" → "requests and billing"
- Catch: "predictable, scalable, and structured" → "predictable and structured"
- Catch: three short sentences of equal length in sequence → vary the length of the third, or fold it in.

### Rule 5 — No empathy openers

Performed intimacy is not felt writing. Banned outright.

- Catch: "Sound familiar?" / "You've been there." / "You know how chaotic this gets."
- Fix: open with the specific situation or its consequence; delete the empathy cue. "Requests arrive by email and chat. Without one place to track them, some fall through."

### Rule 6 — No invented specificity

Cut any number, timeframe, percentage, or stat without a traceable source. Hypothetical specificity used to sound concrete is the cardinal AI tell.

- Catch: "around 12 weeks" (no source) / "studies show 73%" (unsourced) / "significantly faster" with no figure behind it.
- Fix: remove the number and rewrite without it, or flag `[source needed — no data provided]`. Never invent a replacement number. If the client has real, sourced metrics, use those instead.

### Rule 7 — Contrastive thesis: the most common AI thesis shape

"It's not X — it's Y." "This isn't about X, it's about Y." "Not just X — Y." "The problem isn't X. The problem is Y." This supersedes every upstream construction — rewrite it no matter how well-built the sentence otherwise is. (Same ban lives in voice-rules Layer 1.)

- Fix: state Y directly as a positive claim. "Portfolio drift is a feedback-loop failure."

### Rule 8 — Flatness: every paragraph must do something

Signs of flatness: the paragraph restates its heading; every sentence holds the same register; it could describe any tool or any company; the verbs are weak ("allows," "enables," "helps," "can be used to").

Fix: replace one sentence per flat paragraph with a direct, opinionated claim. Name a real thing. Use a strong verb. End on a consequence.

### Rule 9 — Write plainly: one fact, one sentence

Simple declarative sentences. One idea per sentence. Name the specific thing. State what happens. No decoration.

The test: could this sentence appear in a serious newspaper? If it leans on decorative phrases, vague verbs, or dressed-up facts, it fails.

- Decorative (fails): "Communication ends up in two places at once, which creates a fragmented experience."
- Plain (passes): "Requests arrive by email and chat. Some fall through."

Rules: subject, verb, object, then the next sentence. No "ends up," "results in," "leads to," "creates a situation where." No "somewhat," "in some cases," "arguably." If a sentence carries more than one idea, split it. State the consequence in the next sentence, not the same one.

---

## Pass 2 — Structure and content strategy

### Structure 1 — Answer-first intro

The first one or two sentences answer the search query directly — they do not build context first.

- Wrong: "Knowing how to do X is one of the most important things a team can learn..."
- Right: "The fastest way to do X is to start with what you already have, then layer in the harder moves once the basics are in place."

Test: read sentence 1. Does it answer the query? If not, rewrite.

### Structure 2 — A named framework, early

Introduce a simple, memorable, named framework by the end of the intro or as the first H2. Map the sections to it.

- "The [Name] System: 1. [step]. 2. [step]. 3. [step]."
- "The 5 [Models], least to most [axis]: ..."

Test: could a reader sketch the framework from memory after one read? If not, add one.

### Structure 3 — Built for AI extraction (AICTE)

- **A — Answer-first:** covered in Structure 1.
- **I — Intent-matched headings:** headings sound like the search query, not a category. "What You Need to Run X" → "How to set up X so it actually works."
- **C — Clear structure:** bullet lists, numbered steps, comparison tables, 2-to-4-line paragraphs, FAQ entries. Introduce every list with a sentence explaining why it matters.
- **T — Trusted sources:** named examples, sourced metrics, real quotes. "Most teams fail at..." with no source is a red flag.
- **E — Exclusive POV:** every article stakes a clear, arguable position — a framework, a strong opinion, or a model specific to the audience.

FAQs cover the adjacent intent the reader would ask next, not a summary of what was just said.

### Structure 4 — Strong POV: be opinionated, not neutral

Every major section needs at least one sharp, defensible take.

- Strong: "Cold outreach is not the best way to win retainers. Your existing clients are." / "Hourly billing works, but it stops scaling the moment you get more efficient."
- Not a POV: "There are pros and cons to each approach." / "The right choice depends on your situation." / "Both tools have their strengths."

Back every take with reasoning or evidence — opinionated is not the same as unsupported.

### Structure 5 — A copy-paste section: something usable immediately

At least one section per article contains something the reader can lift and use today: a script, an offer structure, a pricing anchor, a message template, a checklist, or a before/after table.

### Structure 6 — Product integration: woven, not bolted on

When the article is for a product, the product appears naturally at multiple points where it genuinely solves the problem under discussion — not only in a dedicated tools section, and never near the conclusion as an afterthought.

- Introduce it early and casually, the first time the problem it solves comes up.
- Use the exact product names from the client KB — never "the platform," "the tool," or "it."
- Tie each mention to the specific workflow step it serves.
- If the product doesn't genuinely fit a section, leave it out of that section.

(Full product-placement and naming rules live in the client's Layer 2 voice file and the client KB. This pass checks that mentions earn their place and use exact names.)

### Structure 7 — Before/after sections

For comparison and workflow-change articles. Keep to 4–6 short bullets per side; the contrast should be visual and fast.

- Before: multiple tools patched together / manual work every cycle / no clear view of the outcome
- After: one place for the workflow / the work happens automatically / the outcome is visible

### Structure 8 — Conversion layer: tie tactics to outcomes

After every model, workflow step, or feature, connect it explicitly to the outcome the reader cares about — saved time, protected margin, less manual work, the ability to scale without adding headcount.

- "This is what moves a team from unpredictable project revenue to stable monthly income."
- "When every request starts with a complete brief, delivery gets faster without hiring."

### Structure 9 — Comparison articles are decision pages, not feature tours

1. **Set the bar first.** Name what the reader actually needs from a tool in this category before evaluating any single tool. Then compare against that bar.
2. **Evaluate against the bar**, not against a feature spec sheet.
3. **Name the operational consequence.** Not "Tool X lacks Y." Instead: "If you run monthly retainers, that missing feature means delivery and revenue live in separate systems — every cycle needs manual reconciliation."
4. **Less admiration, more analysis.** Shorten competitor feature sections; pivot quickly to where each tool breaks for the reader's use case.
5. **Be fair, not neutral.** Make the recommendation.
6. **Keep the cost thread alive** throughout, not just in the pricing table.

### Structure 10 — Honest negatives

Every article that recommends something names the real downsides — specific risks, not "results may vary." In comparisons, every tool gets genuine cons. One honest, specific limitation does more for trust than three paragraphs of praise.

---

## Pass 3 — Production checks

### P3-1 — Em dashes: target zero

Search the document for the em-dash character (—). Replace each with a comma (mild aside), a colon (consequence or explanation), parentheses (brief clarification), or a new sentence (anything more complex). Hard ceiling if any survive: one per 1,000 words.

### P3-2 — No excessive bolding

Bold only the single most important takeaway per section. Not every interesting phrase, not product names mid-sentence, not section summaries.

### P3-3 — Lists introduced with a sentence

Every bullet or numbered list opens with a sentence explaining why the list matters. Never open a section directly with a bullet.

### P3-4 — Locale consistency

Spelling and idiom match the client's locale (US or UK English) consistently throughout. Confirm which from the client's Layer 2 voice file before the pass; never mix the two.

### P3-5 — CTAs: contextual, tied to the workflow discussed

- Wrong: "Try [product] free for 14 days."
- Right: "[Product]'s checkout forms let clients buy your offer directly from your site. Start a free trial to set up your first one."

Place at least one CTA after the main product section and one at the close, each tied to what the surrounding section was actually about.

### P3-6 — Internal links: think in paths

Link to the logical next step for the reader — comparisons, alternatives, migration guides for decision-stage content; not general concept explainers. Never invent a URL; flag missing ones with `[FIND LINK: topic]`.

### P3-7 — Competitor framing: fair, not neutral

- Allowed: "Good tool, built for a different model." / "Strong for internal teams, weak for client-facing work." / "Works for projects, not recurring delivery."
- Not allowed: "Both have their strengths." / "It really depends." / quietly downplaying the client's genuine strengths.

### P3-8 — Sourcing

Every stat, quote, and product claim is sourced inline — hyperlinked at the point of use, traced to the primary source, verified against the live page. No end-of-article source dumps, no "(Source, 2025)" tags, no trusting SERP or AI-overview snippets as the source.

### P3-9 — Final quality gate: four questions

Before marking any article ready, confirm all four. If any answer is no, revise first.

1. Would a real member of the target audience feel this was written for them specifically?
2. Does the article actually help the reader do the thing it promised?
3. Is the core workflow or argument clearly explained, not just named?
4. Where a product appears, does it read as the natural fit for the problem, not a piece that was inserted?

---

## Changelog format

After the edited draft:

```
## What changed

Pass 1 — Sentence level
- Rule [N] [name]: [what changed and where]

Pass 2 — Structure and strategy
- Structure [N] [name]: [what changed and where]

Pass 3 — Production
- P3-[N] [name]: [what changed and where]

Kill list (from voice-rules Layer 1)
- [word/phrase removed]: [section]

Quality gate
- Q1 (written for the reader): pass/revise + why
- Q2 (genuinely helpful): pass/revise + why
- Q3 (workflow/argument clear): pass/revise + why
- Q4 (product earns its place): pass/revise + why

Flagged for the writer
- [Missing first-hand example]: [where]
- [FIND LINK outstanding]: [which — publish blocker]
- [Product fact to confirm]: [which fact, which section]
- [Invented number removed]: [what claim needs a real source or rewrite]
```

One line per fix type, not one line per instance.
