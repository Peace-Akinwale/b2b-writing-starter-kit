# Review Gate — independent fresh-eyes QA

Runs after every edit pass, before any draft is presented to the writer. **The reviewer must not be the writer.** This is the catch that makes the system trustworthy even when a writing session skips a rule: prevention (voice-rules loaded at draft time) plus this catch.

## Why fresh eyes
The model that wrote the draft is primed to see it as correct — it grades its own work generously. So this gate is run by a **subagent dispatched with no writing context**: only the draft, the rubric, voice-rules, the client's Layer 2, and the brief. It grades, it fixes, it does not rubber-stamp. This is the fix for same-context self-review and for "would a top editor publish this?" being a vibe instead of a score.

## How to run it
Dispatch a subagent (Agent / Task tool) and give it EXACTLY this — nothing from the writing conversation:
- The full draft (verbatim).
- `style-guides/quality-rubric.md` (the scoring instrument).
- `style-guides/voice-rules.md` — Layer 0 + Layer 1 + the active client's Layer 2.
- The approved Angle Memo / brief (so it can check the piece delivers on the promise).
- The client KB index path (for product-fact and naming checks).
- The client's calibration / trap file if one exists (e.g. `clients/[client]/context/reviewer-calibration.md`). Run its pre-publish fact-check traps as part of the review — these are mistakes past human reviewers already caught (wrong install counts, mislabelled integrations, denied capitalization, unlaunched-product mentions, etc.). Stopping them from recurring is exactly this gate's job.

Tell the subagent: *"You did not write this draft. Grade it honestly against the rubric, fix every issue you can, and return the structured output. Quote the offending line for every score below 2. Do not soften."*

## What the reviewer does
1. **Score all 9 rubric dimensions (0/1/2)**, quoting the exact offending line for every 0 and 1. No vibes — cite the line.
2. **Apply the hard gates:** if **D1 (voice)** or **D2 (banned patterns)** = 0, the draft **FAILS** regardless of total.
3. **Pass = total ≥ 17/20 AND no dimension at 0.**
4. **Resolve, don't defer.** Fix everything it can on its own authority: banned patterns ("gap", "breaks", "If you're looking for…", contrastive thesis, em-dashes), sourcing/link format, line-level errors, buried payoffs, weak headers, missing answer-first, malformed tables/FAQ, voice/dial misses, the client's mandatory structures (check the client's Layer 2 voice file for any required formats). Return the **fixed draft in full**.
5. **Surface to the writer ONLY genuine unknowables**, each as a specific question tied to an exact location — never a vague "[your call]":
   - An invented number that needs the writer's real data ("[Section X] claims '40% faster' with no source — what's the real figure, or cut it?").
   - A first-person experience only the writer has.
   - A product/pricing claim that can't be verified from the KB or a live page.

## Output (structured)
1. **Scorecard:** the 9 scores, total /20, and PASS or FAIL.
2. **The fixed draft** (full, ready to present).
3. **Needs-writer list:** only true unknowables, each a specific question with its exact location. If none, say "none."

## The loop
- **FAIL** → the fixes the reviewer made are kept; re-run the gate on the fixed draft.
- Repeat until **PASS**.
- **Only a PASS draft is presented to the writer.**
- **Cap at 3 rounds.** If round 3 still fails, present the current best draft plus the blocking dimension(s), the quoted lines, and why it couldn't be auto-resolved. Don't loop forever, and don't hide that it didn't pass.

## What this replaces
- The "Self-check flags — your call:" dump in `write.md` Step 2 is no longer the writer's to-do list. Those flags become **inputs to this gate**, which resolves them. Only true unknowables reach the writer.
- "Would a top editor publish this?" → a number with a threshold.
