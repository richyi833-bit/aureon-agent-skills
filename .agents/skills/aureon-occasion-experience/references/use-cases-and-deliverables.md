# Use cases and deliverable expectations

| Scenario | Minimum tier | Purpose | Outputs | Acceptance |
|---|---|---|---|---|
| Birthday/friendship | CARD | personal recognition | 3:4 final PNG, exact copy, signature | text correct, downloaded file matches preview |
| Graduation/anniversary | STORY | authentic shared memories | scene map, 3–9 scenes, keepsake PNG | dates/facts verified, group photos not cropped |
| Festivals/multilingual greeting | CARD | cross-cultural goodwill | localized image variants | locale, greeting and calendar checked |
| Invitation/RSVP | CARD or CAMPAIGN | communicate event logistics | invitation image, optionally opt-in RSVP | event date/time/timezone verified |
| Employee recognition | CARD or STORY | people engagement | approved appreciation copy and imagery | consent and no sensitive employment claims |
| B2B customer/distributor appreciation | CARD or CAMPAIGN | strengthen relationships | brand card, variants, opt-in CTA | brand, segmentation and opt-in review |
| Seasonal product/brand activation | CAMPAIGN | support awareness and next action | landing page, CTA, measurement schema | events instrumented if claims are made |

## Tier output contract
CARD: brief.md, copy.md, one approved sample, final-card.png (3:4 unless user specifies otherwise), text/brand checks, visual-export parity check.

STORY: CARD plus scene-map.md, index.html, styles.css, app.js, assets/, optional approved audio/gifts, loading/error states, local QA and target-browser release report. No unnecessary SaaS backend.

CAMPAIGN: target market/segment, verified copy variants, brand lock, opt-in CTA, tracking taxonomy (event, definition, privacy, owner), source and handoff. KPI targets remain targets; never fabricate performance.

## Engineering criteria (planning targets, not claimed benchmarks)
- Small entry HTML; do not embed many megabytes of Base64 into one production page.
- Prefer appropriately sized WebP/JPEG image derivatives; use PNG for lossless final cards.
- Preload true first-screen media; lazy-load far-off assets; cap concurrent speculative loads.
- iOS music only after tap; inspect leading silence and decoded playback latency.
- On actual devices test 320px–430px widths, Safari/Chrome and WeChat if required; make image contain/cover behavior deliberate.
- Confirm web-hosted preview, Save button output, spelling and exact dimensions.
- Public repository and static host cannot promise photo privacy. Require user consent or restricted host.
