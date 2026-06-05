# Refresh Brief Template

Optional. The refresh skill (`skills/refresh.md`) works fine with freeform input — just tell Claude what to refresh and where the article lives. Use this template when you want to lock scope before audit (especially for batch refreshes).

Copy this file, rename it to match the article, fill in what's known, leave the rest blank.

---

## Existing article

**Source:** [URL of live article OR file path in `content/`]
**Original publish date:** [YYYY-MM-DD if known]
**Last refresh date:** [YYYY-MM-DD if previously refreshed]
**Client:** [client name, or "own" for your own publishing]
**Content type:** [listicle | comparison | how-to | thought leadership | definitional | statistics roundup | hybrid]

## Why refresh now

Pick the trigger (one or more):
- [ ] Traffic decline — current sessions/month: [N], peak: [M], decline started: [date]
- [ ] Ranking drop — primary keyword position dropped from [X] to [Y]
- [ ] AI Overviews shifted — article no longer cited where it used to be
- [ ] Competitor moved ahead — [URL] published or refreshed something stronger
- [ ] Tool / platform changed — [tool name] deprecated / changed UI / changed pricing
- [ ] Stat freshness — original stats are now [N years] old
- [ ] Planned cadence — quarterly / 6-month / annual refresh per content-type rules
- [ ] Strategic shift — client's positioning or product changed
- [ ] Other: [describe]

## Primary keyword

**Original target:** [keyword]
**Current ranking:** [position] (or "unknown")
**Ranks for instead:** [keyword the article actually ranks for, if different from original]

## Known outdated elements

List anything specific you already know is stale. The audit will catch more.
- [stat/claim/tool/section]
- ...

## Preservation constraints

Anything you want explicitly preserved that the system might otherwise change:
- URL: [keep / can change to: __]
- Title H1: [keep / can change to: __]
- Sections to preserve no matter what: [list]
- Internal links pointing to specific anchors: [list]
- Backlink protection: [list of high-value referring domains if known]

## Scope preference

If you have a refresh path in mind already, name it. Otherwise leave blank for the audit to recommend.
- Preferred path: [Expand | Update | Optimize | Retarget | Merge | Repromote | Rewrite | unsure — let audit decide]
- Hard ceiling on scope: [e.g., "no full rewrite — preserve thesis"]

## Deliverable

- [ ] Refreshed article (full text)
- [ ] Audit report
- [ ] Internal link suggestions
- [ ] Updated meta + slug recommendation
- [ ] Distribution / repromote plan (if path is Repromote)
- [ ] Redirect plan (if path is Merge)
- [ ] Other: [describe]

## Deadline

[when this needs to be ready for client review]

## Notes

[any other context the audit shouldn't have to discover]
