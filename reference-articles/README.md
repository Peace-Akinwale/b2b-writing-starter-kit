# Reference Articles — Your Quality Benchmark

This folder holds your personal quality benchmark article: the one piece of writing whose standard you want to match on every article this system produces.

The original system was built around a specific benchmark article that set the bar for specificity, honest negatives, rhythm, and how examples are introduced. That article isn't redistributable here — but the concept matters. Choose your own.

## What to add here

Find an article whose quality, specificity, and voice you want to match. It could be:

- An article by a writer you respect in your niche
- One of the best pieces you've ever written yourself
- A published piece that raises the bar for what good B2B content looks like in your vertical

Save it here as a markdown file, e.g. `reference-articles/my-benchmark.md`

## How to activate it

Once you've added a benchmark article, add one line to `CLAUDE.md` under Core rules:

```
- **Before writing any draft, read `reference-articles/[your-filename].md`** — this is your quality benchmark. Every article must match this standard: the specificity, the honest negatives, the rhythm, how examples are introduced, when sections end. Not just the techniques — the feel.
```

Then add a short "Why this is my benchmark" section at the top of the article file itself, explaining what specifically to emulate. This context helps Claude apply the right lessons rather than mimic the surface.

## Why this matters

Every article produced by this system passes a quality gate before you see it (`skills/review-gate.md`). The benchmark gives that gate a concrete target, not just an abstract standard.
