# Master Quality Bar

Every article produced by this system must meet these standards regardless of client or niche.

## The core test
Ask: would a discerning editor publish this on the best blog in your space?
- Is it original — does it say something, not just summarize?
- Is it specific — concrete examples, real names, actual data?
- Is it useful — can the reader act on this tomorrow?
- Is it honest — does it acknowledge trade-offs and limitations?
- Is it readable — would a smart, busy person choose to finish it?

If any answer is no, the article is not done.

## What makes content authoritative
1. **Specificity over generality** — "A project tool increased trial-to-paid conversion 15% by adding a single onboarding checklist" beats "some companies see higher conversions with better onboarding"
2. **Opinions with reasoning** — state a point of view and defend it with evidence
3. **Acknowledging complexity** — if something is nuanced, say so and explain the nuance
4. **SME voices** — quote practitioners, researchers, or platform leaders by name. Every company example = company name + specific outcome/metric + named person's quote. All three, every time.
5. **First-person when earned** — only include personal experience that is real and relevant
6. **Honest negatives** — any article that recommends something must name the real downsides. A reader who has been burned before will stop trusting an article that skips the risks. Name them, then show how real practitioners navigated them.
7. **Definitions that reframe** — when introducing a term with common misconceptions, kill the wrong assumption in the first sentence. Don't let it settle. ("A legacy system is outdated not necessarily in terms of age, but whether it costs more to maintain than it returns in value.")
8. **Tools embedded in content** — the best articles give the reader something to use, not just something to read. Decision trees, criteria tables, and milestone checklists turn passive readers into active ones. Only use when the decision is genuinely complex.

## The quality benchmark
The full quality standard for this system is the benchmark article you save in `reference-articles/` (see `reference-articles/README.md` for how to choose and add one). Read it before writing. The benchmark is not just the techniques — it is the feel: how examples are introduced, when sections end, how specificity builds trust across an entire article.

## Structure standards
- **BLUF**: Every section opens with the core point
- **MECE**: No overlap between sections; together they cover the full topic
- **Pyramid principle**: Core idea → supporting evidence → elaboration
- **Deliver on the title**: If the title says "7 ways", there are exactly 7 ways, each substantive
- **Section loyalty**: Each section must keep answering its own header. If the reader has to re-read the H2 to understand what the section was doing, the section drifted

## Voice standards
Voice, tone, the banned-pattern lists, and the per-client personality dial now live in **`style-guides/voice-rules.md`** (Layer 0 craft + Layer 1 global + Layer 2 per-client). Apply it in full. In short: conversational and authoritative, lead with the point, payoff early, personality on, skeptic-proof.

## What this system never produces
- Content that could be published under any company's name without changes
- Sections that repeat what the intro already said
- Advice without examples
- Examples without specifics
- Made-up specificity used to simulate authority
- Undefined internal shorthand or coined phrases that the reader has to decode alone
- Headers that don't tell readers what they'll learn
- Conclusions that just summarize without adding a final insight

## GEO optimization standard
Every article must be structured so AI search engines can extract direct answers:
- H2s that directly state what the section answers
- First 1–2 sentences of every section are a complete, standalone answer
- Tables for comparisons
- Numbered lists for sequential steps
- Definitions for jargon (in simple language, immediately after first use)
