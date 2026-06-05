# Outline Generation

Your job is to turn the research notes into a tightly structured article outline. This is where the thinking happens — the draft should almost write itself from a good outline.

## Outline structure rules
- H2 headers must logically support the article thesis together
- Read the H2s alone — they should tell the full story of the article
- No passive -ing words in headers ("Optimizing" → "How to Optimize" or "Why X Matters")
- Each H2 gets BLUF bullets: core idea first, then supporting points, examples, evidence
- MECE: no overlap between sections, together they cover the full topic
- Section weighting: most important ideas get the most planned depth
- Article must deliver exactly what the title promises

## Process

### Step 0 — Load the Angle Memo
Before generating any hook options, locate the Angle Memo produced by `skills/serp-analysis.md` during research. It contains:
- The target ICP and their specific situation
- The specific pain this article addresses
- The underserved angle (what the SERP is not serving)
- The product feature that owns it
- A proposed article framing (2–3 sentences)

Everything in this outline — the hook, the thesis, the H2 structure — should serve the approved angle. If the Angle Memo can't be found in the session, ask the user before proceeding.

### Step 1 — Hook options
Start from the Angle Memo's "Proposed article framing" — this is the approved starting point. Generate 3 hook options that all deliver the approved angle but explore different patterns for how to open it. Each option should be a different pattern type.

Draw from the 7 patterns in `skills/write.md`: Reframe, Finding, Scenario, Story, Challenge, Historical Thread, Concrete Image. Pick the three that best fit the specific ICP and pain from the Angle Memo — don't default to the same types every time.

For each hook option, name the pattern and show a draft of the first 1–2 sentences.

### Step 2 — Introduction plan
- Which hook you recommend and why (reference how it serves the approved angle)
- Thesis statement: must reflect the underserved angle from the Angle Memo — not a generic summary of the topic
- Promise to the reader: what they'll be able to do after reading

### Step 3 — Intent architecture

Take the PAA coverage map from research and finalize the structural decisions before building the H2 outline. This step turns the query cluster into actual architecture.

**For each H2 candidate:**

Confirm it deserves its own section — the test is whether the answer genuinely requires 250+ words to be complete and useful. If not, demote it to inline or FAQ.

Then write the H2 as a semantic heading. Two options:

- **Question form** — mirrors how a real searcher phrases it: *"How Does [Product] Handle Client Billing?"*
- **Answer-first form** — states the answer directly, making the question implicit: *"[Product] Processes Payments Through Stripe: What That Means for Your Team"*

Both are stronger than generic category headings. "Billing Features" tells the reader nothing about what they'll learn. "How [Product] Billing Works" tells them exactly what they're getting.

**The semantic heading rule:** If a section's primary job is to answer a specific PAA question, the H2 must reflect that question — either as asked or as answered. Generic headings ("Benefits", "Overview", "How It Works") are weaker for AI extraction because they don't signal what query they answer, and weaker for readers who are scanning to find what they came for. The heading and the query should be close enough that a reader searching the question would immediately recognize the section as their answer.

**For each inline answer:**

Note which existing section it belongs in, and where within the section — BLUF (first 1–2 sentences), body, or closing sentence. If the inline answer is the primary question that section exists to answer, it must be in the BLUF, not buried in the body.

**For the FAQ section:**

- Placement: near the end of the article, before the conclusion — standard position
- Each FAQ entry must be answerable in 2–4 sentences. If a question on the FAQ list needs more than 4 sentences to answer properly, move it to its own H2 section instead
- Minimum 3 FAQ entries to justify a standalone FAQ section. Fewer than 3: absorb them as inline answers elsewhere
- Plan the FAQ H2 heading at this step: "Frequently Asked Questions About [Topic]", "Common Questions About [Topic]", or "[Topic]: Quick Answers" — pick based on article tone
- Individual FAQ questions become H3s within the FAQ section

**Output before Step 4:**

A finalized mapping showing which PAA question each section answers, plus the confirmed FAQ list. Annotate each H2 in the outline plan with `[answers: Question]` so the writer knows what each section is responsible for during drafting.

### Step 4 — H2 structure
For each section:
```
## [H2 header — semantic heading from Step 3]
Answers: [PAA question this section is responsible for, if any]
BLUF: [core idea in one sentence — must directly answer the assigned question if one is assigned]
- [supporting point]
- [evidence / example / data]
- [objection to address if relevant]
- [product mention opportunity if natural]
```

### Step 5 — GEO chunking check
For every H2, verify:
- Does the section directly answer a specific question a reader might ask?
- Is the BLUF direct enough to be extracted as an AI answer?
- Are there opportunities for a table, numbered list, or definition box?
- Is there a decision tree, tool comparison (4+ options), or multi-phase process that would be clearer as a visual than as prose?
- Mark those opportunities: [TABLE OPPORTUNITY: describe], [LIST OPPORTUNITY: describe], [VISUAL OPPORTUNITY: describe — decision tree / comparison / timeline / process diagram]

### Step 6 — Secondary keyword coverage
Map each secondary keyword from the brief to the section where it will appear. Mark: `[KW: secondary keyword]` next to the relevant H2.

### Step 7 — Section depth targets
For each H2, assign a rough word count target based on importance:
- Core sections (the article's main argument): 300–500 words
- Supporting sections: 150–300 words
- Brief sections (definitions, quick explanations): 100–150 words

The most important sections must get the most depth. State the target next to each H2 so the writer knows where to go deep.

### Step 8 — Conclusion plan
- Core argument summary
- Practical next step for the reader
- One closing insight that adds value beyond what the body covered

### Step 9 — Title brainstorm
Before finalizing the working title, generate 20 variations. The first title is almost never the best one. Use these frames — mix and match, don't skip:

- **How-to**: "How to [outcome] Without [common obstacle]"
- **Number-led**: "X Ways to [outcome]" / "X [Things] That [Result]"
- **Opinion / contrarian**: "[Conventional thing] Is [wrong]. Here's What Actually Works."
- **Antagonistic**: "Stop [doing X]"
- **Fear angle**: "The [X] Mistake That [consequence]"
- **Specific audience**: "[Topic] for [Specific Role / Context]"
- **Direct question**: "Why Does [X] Happen?" / "Is [X] Actually Worth It?"
- **Direct benefit**: "Get [Specific Outcome] With [Approach]"
- **Pop culture or analogy reference**
- **Alliterative**

Write all 20 before evaluating any. Then present them to the user: "Here are 20 title options — pick one or mix elements." Use the chosen title going forward.

## Present the outline
Show the full outline clearly. Then say:

"**Waiting for your approval.** Review the outline and either:
- Say 'approved' to proceed to the draft
- Leave comments or changes and I'll revise before drafting"

Do not proceed until the user explicitly approves.
