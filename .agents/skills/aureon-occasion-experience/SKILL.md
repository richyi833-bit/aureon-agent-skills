---
name: aureon-occasion-experience
description: Design, build and validate personalized or branded occasion experiences (CARD, STORY, CAMPAIGN) with evidence-based quality gates, deterministic typography, mobile browser QA, and optional autonomous/no-approval runs.
---
# AUREON Occasion Experience Studio — V1.2
An Agent Skill for repeatable occasion experiences. A Skill is a workflow specification, not a trained model or a guarantee of an autonomous workforce.

## When to use
Birthday, wedding, graduation, anniversary, invitation, festival greeting, employee recognition, customer/distributor appreciation. Choose exactly ONE delivery tier. Do not build a website if only a greeting card is requested. Do not reuse personal source photographs without permission.

## Modes and truthful approval
- HUMAN_REVIEW (default): stop for copy and visual approval before building.
- AUTONOMOUS_EVALUATION (only when explicitly authorized): proceed without user review, but generate `assumptions.md`, self-review evidence and every phase gate result. Label copy and visual master `AUTO_SELECTED`, NEVER `USER_APPROVED`. Do not claim real-person facts; fictional characters and venues must be marked fictional.
- In either mode, a P0 defect blocks RELEASE_READY. If a real-device test is unavailable, release status is `LOCAL_CANDIDATE` or `DEPLOYED_NOT_DEVICE_VERIFIED`, not "fully accepted." A user asking to skip approval does NOT authorize fabricating tests.

## Mandatory workflow — no skipped phase artifacts
0. Read `references/use-cases-and-deliverables.md`, `references/autonomous-mode.md`, `references/quality-gates.md`, `references/pilot-failure-registry.md`, `references/typography-and-image-repair.md`, `templates/delivery-contract.md` and `templates/acceptance-report.md`.
1. BRIEF: produce `brief.md` and `assumptions.md` using `templates/assumption-ledger.md`. Record exact spelling, calendar, target devices, privacy, users, constraints, success metrics, unknowns and fictional vs verified facts.
2. STORY: produce `copy.md`, `characters.md` if people appear, and `scene-map.md`. Map each scene to a distinct narrative fact/visual motif. Avoid six virtually identical frames. Validate scene text against character continuity and verified inputs.
3. MASTER: create ONE representative art sample; inspect exact names, faces, date, logo, crop and cultural references. Keep editable image source. For AUTONOMOUS_EVALUATION run an independent critical review (ideally separate reviewer/agent) and log `AUTO_SELECTED` with reasons and failed alternatives. Aesthetic acceptance remains provisional.
4. BUILD: create the smallest suitable output. CARD: PNG plus editable or reproducible typography. STORY: `index.html`, `styles.css`, `app.js`, `assets/`, optional audio, genuine navigation, saveable 3:4 card. CAMPAIGN: localized assets, consented CTA and event definitions. Avoid multi-megabyte Base64 entry HTML; split assets, prefetch sparingly, show loading/errors, comply with iOS tap-to-play.
5. VERIFY: run `scripts/validate_skill.py` for skill integrity, `scripts/qa_guard.py` for a project's static preflight, and `scripts/qa_browser.py` with a project-specific `qa-contract.json` where Playwright is available. Do not use test assertions containing `or True`, `|| true`, unconditional catch-and-pass, or permanently mocked downloads as evidence. A passing test must demonstrably fail against a deliberately broken fixture. Record screenshots and runtime errors. Check 320/390/430px, visible title/CTA, image crop, no-JS fallback if claimed, exact CJK glyphs, preview/export parity, iOS save, audio click-to-audible, privacy and network cold load. See `references/quality-gates.md`.
6. RELEASE: an atomic commit, versioned candidate and rollback. Verify HTTPS and page title. Distinguish build success, browser simulation and real iPhone Safari/Chrome/WeChat acceptance. Never publish private photos in a public repo without explicit consent.

## Delivery tiers
- CARD: brief, approved/auto-selected copy, sample/master, verified 3:4 PNG (or requested ratio), input source, QA.
- STORY: CARD + scene map, distinct scene assets, complete mobile site, navigation, tests, deployment package and rollback.
- CAMPAIGN: audience, correct locale, opt-in CTA, privacy review, measurement schema and the requested landing assets; KPI targets must never be represented as achieved results.

## Release gate rules
- **P0 block**: uncaught JS exceptions on any critical journey; broken navigation; wrong recipient name/date; invalid/incorrect saved card; broken or missing media required for completion; leaking unapproved private data; false test evidence.
- **P1 block for target channel**: title/CTA clipped on 320px; unreadable mobile typography; unsupported no-JS fallback claim; important photo crop; image-loading blank without recovery; inconsistent shared title.
- Anything not actually executed is `UNTESTED`, not PASS. When required device or browser unavailable, candidate can be handed off with explicit unresolved gates, never silently certified.

## CJK and design fidelity
For names, brand, dates and signatures use deterministic font/vector text rather than generative raster characters; compare zoomed proof. Correct only the bounded defect in a locked visual master. Save/export must be the SAME final composite shown in preview. See `references/typography-and-image-repair.md`.

## Required handoff
Deliver verified artifacts and links, files generated, measured vs target values, phase-gate verdicts, test evidence, outstanding FAIL/BLOCKED/UNTESTED, hosting/privacy limits and rollback. No invented speed improvements, customers, commercial ROI, autonomous agents or device tests. Resume claims follow observed evidence, not producer self-ratings.

## References
- `references/use-cases-and-deliverables.md`
- `references/autonomous-mode.md`
- `references/quality-gates.md`
- `references/pilot-failure-registry.md`
- `references/typography-and-image-repair.md`
- `templates/delivery-contract.md`
- `templates/assumption-ledger.md`
- `templates/acceptance-report.md`
- `templates/browser-qa-contract.example.json`
- `scripts/qa_guard.py`, `scripts/qa_browser.py`, `scripts/validate_skill.py`
