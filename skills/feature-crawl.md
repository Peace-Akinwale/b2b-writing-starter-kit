# Feature Crawl

Use this when the article needs accurate product coverage from a software company's own website instead of memory or partial notes.

## When to run it

Run the feature crawl whenever the article is any of these:

- A direct product comparison
- An "X alternatives" article
- A "best tools/software/platforms" listicle
- A pricing comparison
- A product-led article where missing a feature, plan, integration, or product page would weaken the piece
- A client KB build where you need a complete feature map before writing

## What it solves

The problem is not "find every page on the site." The problem is "capture the full product map with source links."

The script is designed to:

- Check `robots.txt`
- Read sitemap files
- Prioritize feature, product, pricing, integration, and solution pages
- Skip obvious noise like blog posts and legal pages
- Save a markdown report with source links you can verify later

## How to run it

For a single product:

```powershell
python scripts/feature_crawl.py example.com
```

For competitors in a comparison:

```powershell
python scripts/feature_crawl.py asana.com
python scripts/feature_crawl.py clickup.com
python scripts/feature_crawl.py monday.com
```

The default output location is:

`C:/AKINWALE/writing/tmp/feature-crawls/[domain].md`

## What to extract from the output

Use the generated markdown to capture:

- Core product/feature pages
- Pricing and plan coverage
- Integrations that matter in comparisons
- The exact language the company uses for its product
- Source links for every important feature mention

## Required behavior in comparison/listicle research

For any comparison, alternatives post, or listicle:

1. Run the crawl for the client's domain
2. Run the crawl for every compared product/domain
3. Read all crawl outputs before writing gap analysis
4. Use the source links in the crawl output when making product claims
5. If the crawl does not support a feature claim, do not assume it exists

## Output handling

Do not dump the raw crawl into the draft.

Instead:

- Use it to complete the knowledge base
- Use it to build a feature coverage checklist in research notes
- Use the links for verification when a claim matters to the argument
