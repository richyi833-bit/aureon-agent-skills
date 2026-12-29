# Input / output and acceptance contract — V1.2

Project / occasion / purpose / intended user:
Tier: CARD | STORY | CAMPAIGN
Mode: HUMAN_REVIEW (default) | AUTONOMOUS_EVALUATION (only if explicitly permitted)
Verified facts, exact names, rare CJK glyphs, dates/weekday/timezone and venue:
For fictional demo: explicit invented assumptions in assumptions.md, no private source photos:
Tone, character bible, narrative motif and desired diversity of scenes:
Brand, original logo source, permissible images and image rights:
Must-not-say text and privacy / distribution channel:
Device browsers (320px, 390px, 430px; Safari/Chrome/WeChat if relevant):
Required interactions and audio:
Expected output file formats, dimensions and editable source:
Hard limits: file size, performance target, language, time and token budget:
What does success mean? (user journey, visual, accessibility, source QA, true download):
Tool permissions available for tests, deployment and device verification:

## Approval / autonomous gates
- COPY: USER_APPROVED / AUTO_SELECTED / BLOCKED. Evidence in copy.md.
- MASTER: USER_APPROVED / AUTO_SELECTED / BLOCKED. Evidence in visual sample.
- QA: PASS / FAIL / BLOCKED / UNTESTED for each release-critical test.
- User allowing no approval never allows skipping tests or claiming user approved.

## Reusable prompt
Use AUREON Occasion Experience Studio, tier [CARD/STORY/CAMPAIGN] and mode [HUMAN_REVIEW/AUTONOMOUS_EVALUATION]. Occasion [..], people/audience [..], exact facts [..], original materials [..], no-go [..], target device [..], expected outputs [..]. Read all mandatory V1.2 references. For autonomous mode create an assumptions ledger and mark chosen copy/master AUTO_SELECTED. Enforce P0/P1 fail gates. Perform static checks and contracted browser journey, including runtime error capture, 320px clipping and no-JS if claimed; write evidence. If real-device or deployment tools are missing mark UNTESTED/BLOCKED. Never fabricate screenshots, URLs or performance metrics.

## Handoff
Deliverables and verified links:
Test logs and executed device/browser:
What remains FAIL / BLOCKED / UNTESTED:
Privacy / source authorization:
Release commit and rollback if real:
