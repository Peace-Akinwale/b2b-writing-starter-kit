# Brand Pitch - Job Search and Freelance Outreach

For deep, brand-specific pitches where you need more than a cold email. Use this when you say "research this company for a pitch", "can I pitch them?", "who should I contact?", "build me a pitch packet", or any variation where the outreach must be insanely relevant and genuinely useful to the brand.

This skill is the master workflow. It does the diagnosis, idea generation, proof matching, and packet assembly. Then it hands the final message writing to `skills/cold-email.md`.

---

## What this skill produces

One `PitchPacket` per target. The packet combines:

1. useful brand-specific thinking
2. proof that you can actually do the work

The packet contains these artifacts:

- `TargetBrief`
- `BrandMemo`
- `IdeaCard` (lead idea)
- `IdeaCard` (backup idea)
- `ProofBundle`
- `PitchPacket`

---

## Non-negotiables

- Stay writer-first. Do not pitch YouTube shows, podcasts, or media formats you don't want to do.
- Pitch only two value types:
  - strong written editorial/content ideas
  - AI-assisted content/process improvements, but only when public evidence shows the brand already cares about that
- Treat proof as additive, not optional. Every strong pitch must say:
  - "here is a useful idea for your world"
  - "here is the work that proves I can execute it"
- Include **two public sample links** in every packet. Samples are mandatory.
- Prefer bylined samples when the fit is strong or you ask for bylined-only proof.
- Use testimonials and project pages as supporting proof, not replacements for samples.
- Include one explicit `problem/opportunity line` backed by public evidence.
- If there is no defensible brand-specific idea, say the target is weak and stop. Do not manufacture relevance.
- Do not reject a target just because the company is bigger than your previous clients. Reject only if the idea/proof fit is weak.
- No vague research. Every claim must be tied to a public source or clearly labeled as an inference.

---

## Inputs

Accept input from chat or from a file in `briefs/outreach/`.

Minimum input:

1. `company`
2. `contact`
3. `role`
4. `channel` - email, LinkedIn, or both
5. `why now`
6. `primary offer` - writing, process-improvement, or both

Helpful extra context:

- target website
- LinkedIn profile or post
- job post or public announcement
- sample links you explicitly want to use
- any first-person reason you care about the brand

Ask only for what is missing and only when it changes the quality of the pitch.

---

## Step 1 - Build the `TargetBrief`

Normalize the target into this structure:

- Company
- Contact
- Role
- Channel
- Website
- Link to public signal or job post
- Why-now trigger
- Primary offer
- Sample preference
- Your notes

If you provide multiple possible contacts, choose the person who most likely owns content, editorial, SEO, or content operations. Say why.

If the target is obviously weak from the start, do not fake momentum. Flag it early.

---

## Step 2 - Run the Brand Analyst

The Brand Analyst builds the `BrandMemo`.

### Source priority

Use sources in this order:

1. the company's website, blog, docs, newsroom, and resource center
2. the contact's public LinkedIn posts or profile
3. a public job post if one exists
4. product pages if the pitch touches search content, comparison content, or content processes
5. public interviews, podcasts, or press only if they reveal actual priorities

### Minimum evidence bar

Do not proceed to ideation until you have:

- at least **three** public sources
- at least **one** source that lives on the company's own surface
- at least **one** recent signal when a recent signal is available
- enough evidence to name one real gap, opportunity, or content motion

If this bar is not met, mark the target `low-confidence` or `weak`.

### Extract only what matters

Capture:

- who the brand writes for
- what they currently publish
- what type of content they appear to invest in
- what they appear to care about now
- whether they show public signs of caring about AI workflows, content ops, editorial systems, or search visibility
- one to three specific gaps or opportunities
- the exact evidence that supports each point

### `BrandMemo` format

Output:

- `Audience`
- `Current content motion`
- `Current priorities`
- `Public signals for process/AI relevance`
- `1-3 opportunities`
- `Pitchability verdict`

The verdict must be one of:

- `writing`
- `process-improvement`
- `both`
- `weak target`

Also assign a confidence label:

- `high`
- `medium`
- `low`

---

## Step 3 - Run the Narrative Strategist

The Narrative Strategist turns the memo into one lead idea and one backup idea.

Each `IdeaCard` must include:

- `Idea territory`
- `Illustrative angle or title`
- `Surface` - blog, resource center, comparison page, landing-page support, newsletter, or editorial series
- `Audience`
- `Why this matters now`
- `Why this is useful to the brand's audience`
- `Why you can do this well`
- `Public evidence`

### Idea rules

- Generate ideas that are independently useful, not generic praise disguised as strategy
- No vague "do more thought leadership" or "you should post more content"
- Stay grounded in what the brand already publishes or clearly needs
- Favor ideas that show editorial judgment, information gain, or useful framing
- Treat the pitch as an opening to ongoing work, not a request to write only one post
- Lead with an editorial territory or recurring content lane you could own, then use one example angle or title only as proof that the thinking is concrete
- A process-improvement idea is allowed only when public evidence shows the brand cares about AI workflows, content ops, editorial systems, or search processes
- If the process idea is weaker than the writing idea, keep it as a backup or drop it

The lead idea should be the one you would be happiest to execute and can prove best.

---

## Step 4 - Run the Proof Matcher

The Proof Matcher builds the `ProofBundle`.

### Proof source priority

1. user-provided sample links
2. your live portfolio site
3. relevant public pages linked from the portfolio hub
4. your testimonials page
5. your about page
6. relevant local portfolio files

### Supporting proof sources

Use these only when they genuinely strengthen the packet:

- testimonials from your portfolio/about pages
- process or project pages that demonstrate how you work

### Selection rules

- Always include **at least two** public sample links
- Use **three** public sample links when the extra sample strengthens the proof burden without making the pitch noisy
- Prefer **1 close-match sample**, **1 range sample**, and optionally **1 pure writing-quality sample**
- Prefer bylined samples when possible
- If the best-fitting sample is ghostwritten but publicly attributable through the portfolio/testimonial layer, it can still be used
- If you explicitly ask for bylined-only samples, obey that
- Add one optional testimonial or project proof only if the pitch includes a real process/AI angle

### `ProofBundle` format

Output:

- `Sample 1`
- `Why it fits`
- `Sample 2`
- `Why it fits`
- `Sample 3`
- `Why it fits`
- `Optional proof`
- `Why it helps`

If proof is weak for the lead idea, downgrade the idea or change the target.

---

## Step 5 - Run the Outreach Writer

The Outreach Writer turns the memo, ideas, and proof into a `PitchPacket`.

Build:

- one-sentence relevance thesis
- one explicit `problem/opportunity line`
- one lead idea territory to mention
- one backup idea to keep in reserve
- one email
- one LinkedIn DM
- follow-up 1
- follow-up 2
- claims-to-verify checklist

### Composition rule

Read `skills/cold-email.md` before writing the final outreach copy.

Use `cold-email.md` as the final composition layer:

- Ferriss-style discipline
- short paragraphs
- clear CTA
- proof-led structure
- warm but concrete language
- ongoing-fit framing instead of a one-post-only ask unless you explicitly want a single-post pitch

The LinkedIn version should say the same thing as the email, but under tighter constraints.

---

## Step 6 - Run the Skeptic Editor

The Skeptic Editor rejects the packet if any of these are true:

- the lead idea could fit almost any SaaS company
- the opportunity line is not supported by public evidence
- the proof links do not clearly support the idea
- the process/AI angle is mentioned as curiosity instead of value
- the message sounds like admiration plus availability instead of relevance plus proof
- the packet uses vague praise, fake urgency, or consulting theater
- the writing is bloated, hedged, or too abstract

Fix the packet before presenting it.

---

## Step 7 - Persist useful work

For efficiency, use:

- `briefs/outreach/` for target input files
- `tmp/outreach-research/` for saved `BrandMemo` and `IdeaCard` outputs

Default filename patterns:

- `briefs/outreach/[company]-brief.md`
- `tmp/outreach-research/[company]-[yyyy-mm-dd].md`

If the target has already been researched recently, reuse what still holds and refresh only what may have changed.

---

## Step 8 - Present the final `PitchPacket`

Show:

1. `TargetBrief`
2. `BrandMemo`
3. `Pitchability verdict`
4. `Lead idea`
5. `Backup idea`
6. `ProofBundle`
7. `Email draft`
8. `LinkedIn draft`
9. `Follow-up 1`
10. `Follow-up 2`
11. `Claims to verify`

End with:

> "Does this feel genuinely useful to the brand, and do these samples prove the point well enough?"
