# Visual Explainer

Generate self-contained HTML pages that visually explain comparisons, decision trees, timelines, workflows, and data stories for articles. Use this when a visual asset would serve the reader better than prose or a markdown table.

## When to use

- An article needs a decision tree or "which option fits your situation" tool
- A process has multiple phases that benefit from a visual timeline
- A tool comparison has 4+ options and 3+ criteria — beyond what markdown handles cleanly
- A framework or workflow needs to be shown, not described

## Step 1 — Pick the right diagram type

| Content | Best approach |
|---|---|
| Tool/option comparison (4+ rows, 3+ cols) | Semantic HTML `<table>` |
| Decision tree / which-option-fits-you | Mermaid flowchart |
| Multi-phase process or roadmap | CSS timeline with alternating cards |
| Framework or system architecture | CSS Grid cards with flow arrows |
| Metrics or benchmark data | CSS Grid + Chart.js |
| Investigation or source map | CSS Grid + Mermaid hybrid |

## Step 2 — Build it

All output is a single self-contained HTML file. No external assets except CDN links (Mermaid, Chart.js, Google Fonts).

**Design requirements:**
- Use a distinctive Google Fonts pairing — not Inter or Roboto as defaults
- CSS custom properties for all colors, supporting light and dark mode
- WCAG 2.1 AA minimum: 4.5:1 contrast for text, 3:1 for UI components
- Never use color alone to indicate status — pair with shape or text label
- Staggered fade-in animations on load; respect `prefers-reduced-motion`
- Mermaid diagrams: include zoom controls (+/−/reset) and Ctrl/Cmd+scroll panning with `grab` cursor

**The design test:** "If you replaced the styling with a generic dark theme and nobody would notice the difference, you haven't designed anything." Every visual should look like it was made for this specific article.

## Step 3 — Deliver

Save to `C:/AKINWALE/writing/content/visuals/[article-slug]-[diagram-type].html`

Tell the user the full file path so they can open it in a browser. On Windows, they can open it with: `start [filepath]`

## Notes

- Only generate a visual when it genuinely helps the reader — not as decoration
- If the article already has a decision tool described in prose, ask whether a visual version is wanted before building
- Visuals saved here can be sent to clients alongside the article draft as supplementary assets
