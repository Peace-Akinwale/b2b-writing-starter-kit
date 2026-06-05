# Edit Pass

This runs twice. First pass: immediately after the draft is written, before the user sees it — apply the full checklist silently. Second pass: after the user reviews and leaves comments — apply the full checklist again plus all user feedback, then proceed to internal links. Both passes are brutal. Fix everything.

> **For high-stakes pieces, follow this checklist with `skills/universal-edit-pass.md`** — a deeper, sentence-level and structural pass (subject-verb-early, passive-actor naming, AI-tell detection, answer-first intros, comparison-as-decision, the money thread). It's the deep edit a full production setup runs after this one. Run it after this checklist, before the review gate.

## Editing checklist — apply every item

> All voice and banned-pattern items below defer to **`style-guides/voice-rules.md`** (Layer 1 global + Layer 2 per-client) as the source of truth. Where this checklist and voice-rules differ, voice-rules wins. Load it before this pass.

### Structural integrity
- [ ] **MECE** — Are sections Mutually Exclusive (no significant overlap between sections) and Collectively Exhaustive (no gap — every promise the title, intro, and headers made is fulfilled in the body)?
- [ ] **Chekhov's Gun** — Every promise made in the title, headers, or intro is delivered in the body. "7 strategies" gives strategies, not tips. A header promising "how to build X" leaves the reader capable of building X. Find every promise and confirm it's kept — or cut the promise.
- [ ] **Reader's Draft** — Does the article open with the insight, not the backstory? Kill all throat-clearing — any context, background, or buildup that appears before the core point of the intro or a section. The answer comes first.
- [ ] **Zoom in** — Is the article too broad? Does it try to cover everything shallowly instead of going deep on one specific, valuable angle? Flag any section that reads like a survey.
- [ ] **High-concept headers** — Every H2 delivers standalone value to a skimmer who only reads the headers. "Add your title, key interest, and URL to your LinkedIn profile" beats "Optimize your LinkedIn profile." Test: if the reader only reads the H2s, how much value do they get?
- [ ] **80/20 How/Why** — Is the article at least 80% practical (concrete tips, frameworks, processes, named examples) and no more than 20% explanation? If sections are heavy on "why this matters" and thin on "here's exactly how," flip the ratio.

### Structure
- [ ] Does each section open with the core idea? (BLUF — bottom line up front)
- [ ] Does each section stay loyal to its heading promise all the way through, or does it drift into a neighboring idea?
- [ ] Has the most obvious objection per section been addressed?
- [ ] Is sufficient evidence provided for every major claim?
- [ ] Does the article deliver exactly what the title promised?
- [ ] Are all H2s in parallel grammatical format?
- [ ] Does the article read coherently from intro to conclusion?

### Language
- [ ] Dense word choices: "novel" not "something new", "worldwide" not "on a global scale"
- [ ] Weasel words replaced with specifics: "experts believe" → name the expert; "business outcomes" → the actual outcome
- [ ] Jargon defined explicitly on first use
- [ ] All filler removed: very, really, just, actually, basically, simply, essentially
- [ ] Active voice throughout — fix any passive constructions
- [ ] Sentence payoff arrives early enough. If the key action, noun, or claim lands at the tail end, rewrite the sentence so the point comes sooner
- [ ] Coined phrases and internal shorthand are explained immediately on first use, or replaced with plainer language

### Voice
- [ ] **AI-isms & negative parallelism purged** — checked against `style-guides/voice-rules.md` § Layer 1 (AI-sounding phrases, contrastive thesis, all three negative-parallelism forms, em-dash = zero). That list is the source of truth; nothing is restated here.
- [ ] Sentence structure varied — no three sentences of the same length in a row
- [ ] Repeated groups of three are earned, not reflexive. If the prose keeps falling into triads, break the pattern unless all three items are genuinely necessary
- [ ] Does it sound like a practitioner or a summarizer?
- [ ] Human English check — Human English has persistent, subtle unpredictability in rhythm, register, and resolution. Flag if:
  - Every sentence holds the same register (too consistent = AI tell)
  - Rhythm is predictable after three sentences (vary it)
  - Every section closes with a clean resolution (let some just stop)
  - Emotion is declared rather than carried by sentence structure
- [ ] **Steelmanning** — Has the article pre-empted the reader's strongest objection? Surface the concern explicitly, give the theoretical rebuttal, then the practical rebuttal with data. The objection that goes unaddressed is the one the reader uses to dismiss the piece.
- [ ] **Make the reader feel smart** — When arguing against conventional wisdom, does the article acknowledge why reasonable people hold the current belief before challenging it? Readers who feel called stupid for their existing approach stop reading.
- [ ] **Leave the armchair** — Any unfair judgment? Any claim that makes hard things sound easy? Any opinion stated without data? Cut baseless conjecture — if there's no evidence, there's no claim.

### Your Voice
This is the writer's byline. Apply these checks last — after all structural and line-level fixes, read the article as the writer.

- [ ] **Sounds like the writer** — conversational and chatty, not polished-corporate. Would a reader recognize this as distinctly theirs?
- [ ] **Personality present** — opinions stated plainly, emphasis where it belongs. Does "damn" or a similar word appear in any section where the moment genuinely earns it? If the whole article is safe and measured, something is missing.
- [ ] **First person is real** — "I", "I've seen", "what I do" — not hedging, not performed. Does it land as genuine?
- [ ] **Flair in every section** — is there at least one sentence per section that could only come from this writer? A turn of phrase, an unexpected word choice, a line that lands and stays with you. If a section reads like it could have been written by anyone, rewrite the best sentence until it can't.
- [ ] **No abstractions without anchors** — every abstract point has a specific example, a named thing, or a number behind it. Chatty doesn't mean vague.
- [ ] **Cool, calm, and exciting** — no manufactured energy, no corporate detachment, no word salad. Just real, specific, engaging sentences.

### Specificity
- [ ] Every example is concrete and named, not generic
- [ ] No fabricated specificity — invented numbers, distances, time spans, or scenario details that only exist to make a sentence sound concrete
- [ ] All statistics are sourced inline — hyperlinked to the original source, not just "studies show" or "(WordStream, 2025)"
- [ ] No repeated statistic unless the second use adds a distinct insight the first use did not carry
- [ ] No vague attribution — "experts say" → name the expert; "research shows" → name the research
- [ ] No unattributed direct quotes — every quoted line has "said / according to / wrote [name]"
- [ ] Product mentions feel like helpful tips, not promotions

### GEO check

This section applies to every article, every client. All articles this system produces are optimized for Google ranking and AI engine citation.

- [ ] **Answer in first 40–60 words.** Does the intro deliver a direct, standalone answer to the primary keyword question within the first 40–60 words? If not, rewrite the opening until it does. This is the unit AI systems extract for featured snippets and AI overviews — it must work out of context.
- [ ] **Named entity count.** Count the named entities (tools, companies, people, studies, frameworks, standards) in the article. Pillar content (2,000+ words): minimum 15. Standard articles (under 2,000 words): minimum 8. If below threshold, add specific named examples — not generic padding.
- [ ] **Comparisons in HTML tables.** Any section comparing tools, options, pricing, or approaches must use an HTML `<table>` — not a prose list, not an image. Tables are extractable; images and prose lists are not. If a comparison section uses prose or images, convert it.
- [ ] **Quotable proof block present.** Confirm the article contains at least one proof block: a stat + its source + implication in 2–3 sentences, written to make sense completely out of context. If none exists, create one from the strongest stat in the article.
- [ ] **Original data or insight present.** Confirm the article contains at least one element not found in competing articles: an original synthesis, reframed stat, exclusive named example, or practitioner perspective from research. If missing, flag: *[no original angle — add one before publish]*
- [ ] Every H2 opens with a direct, extractable answer (1–2 sentences that work standalone)
- [ ] Tables, lists, and definition callouts are properly formatted
- [ ] Secondary keywords appear naturally in context
- [ ] **PAA coverage** — for every PAA question the outline assigned to a section, confirm it was answered. Specifically:
  - Inline answers: is the answer actually present in the right section, or did it get buried or dropped during drafting?
  - PAA-assigned H2 sections: does sentence 1 of that section directly answer the assigned question as a standalone statement?
  - Semantically worded headings: does the section's first sentence answer the question the heading implies?
- [ ] **FAQ entries** — each entry passes this checklist:
  - Direct answer in sentence 1 (complete, not deferred)
  - 2–4 sentences total
  - Self-contained (makes sense without reading the rest of the article)
  - No warmup or question restatement
  - Factual claims linked to source inline (not end-of-entry tags)
  - Question is an H3, not a bolded paragraph or H2

### Final read
Read the full article aloud (internally). Fix anything that:
- Requires re-reading to understand
- Delivers the point too late in the sentence
- Sounds specific but not believable
- Sounds stiff, corporate, or like it was written by committee
- Has a section that drags or repeats what was already said

### Final quality gate — every article, every client

Before the draft is presented, confirm all four. If any answer is no, fix it first.

- [ ] **No AIisms** — no AI-sounding phrases, contrastive thesis constructions, passive voice without purpose, empty intensifiers, banned openers, or brochure verbs anywhere in the article. The Voice and Language checklists above covered this — this is the confirmation that they ran and nothing slipped through.
- [ ] **Clear flow** — a reader who has never seen the brief can follow the article from intro to conclusion without losing the thread. Each section earns its place, transitions aren't jarring, and the article ends when it's done — not when a closing insight was manufactured to round it off.
- [ ] **Right product callouts** — every product mention uses the exact name from the client KB, solves a problem the article actually raised, and reads as a helpful tip rather than a pitch. No generic references ("the platform," "the tool"), no callouts that feel inserted, no product named in a section where it doesn't earn the moment.
- [ ] **No jargon or weird phrasing** — every term a non-expert might not know is defined on first use. No coined phrases without explanation. No sentences that require re-reading to parse. No word choices that would make a fluent English reader pause.

## After the edit
Present the final edited article and say:
"**Edit complete.** Proceeding to internal link suggestions."

Then immediately run Stage 5 from the orchestrator (internal links).
