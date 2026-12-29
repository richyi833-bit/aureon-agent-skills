# Real pilot defect registry — regression sources

These are **observed instances from two independently created fictional wedding demos and a birthday microsite**, not platform-wide statistics or an A/B trial. The wedding runs did not have identical visual inputs or proven zero-intervention conditions.

| ID | Pilot observation | Why earlier QA missed it | Required future gate |
|---|---|---|---|
| BDAY-01 | Recipient character in AI-generated raster greeting card got an extra stroke | Prompt correctness mistaken for glyph correctness | Name glyph zoom + deterministic overlay/source PNG parity |
| BDAY-02 | ~21 MB inlined HTML slow/blank on first iPhone visit | Desktop test and cached loads mistaken for uncached phone | Split media, first-visit cold-load test, recovery UI |
| BDAY-03 | Piano clip began with ~4.37 seconds silence | Triggered play != audible music | Inspect leading silence, measure click-to-audible |
| BDAY-04 | Internal/draft title exposed in Safari | Metadata not locked with the design | Browser title/OG/iOS-share title review |
| WB-WED-01 | `cardPreloaded` referenced but not declared on invite transition; page still displayed | Only visible route success checked, missing `pageerror` listener | Every critical route must report zero runtime exceptions |
| WB-WED-02 | Claimed JS-disabled long-page fallback but overflow locked scrolling | No actual JS-disabled scroll test | Disable JS + wheel/PageDown + inspect scrollY |
| WB-WED-03 | 320px invite heading outside visible viewport | Only horizontal overflow checked | Critical heading/CTA bounding box test at 320px |
| WB-WED-04 | Generated watermark in approved visual master | Review focused on general composition | Art asset watermark/rights QA |
| GPT-WED-01 | Test contained `assert ... or True` | Test suite itself not reviewed | No-op assertion lint + negative fixture |
| GPT-WED-02 | Six different story moments reused crops of one portrait | Visual style uniformity over-optimized | Scene-vs-visual differentiation matrix |
| GPT-WED-03 | Browser save was intercepted/mocked but counted as verified | Mocked action accepted as user-visible outcome | Reopen true PNG or mark UNTESTED |
| BOTH-01 | Generator and evaluator were essentially the same agent | Producer self-certification bias | Independent reviewer if possible, otherwise SELF_REVIEW_ONLY |

## Repair principle
A defect is not solved at the Skill level until both (1) the instruction requires a check AND (2) the check can fail on a known broken example. Document remaining environmental limits.
