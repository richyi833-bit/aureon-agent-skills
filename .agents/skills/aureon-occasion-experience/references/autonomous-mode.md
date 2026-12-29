# No-user-input / autonomous evaluation protocol

A request to "run the whole Skill without my approvals" is permission to use an **explicitly fictional example**, not permission to misrepresent fictional assertions as external fact, claim an artifact exists before generation or turn off testing.

## Deterministic project bootstrap
1. Choose tier, occasion, target user and interaction depth from the request.
2. Create `assumptions.md`: for EVERY invented personal fact, assign ID, value, fiction marker, rationale, impact, and replaceability. Fix dates including weekday and timezone consistently. A true person or venue may NOT be invented and passed off as verified.
3. Define minimum viable user journey and output contract before creative production.
4. Create character bible with ages, roles, continuity anchors and differentiating habits; for six-scene stories provide at least three specific motifs and at least three distinct scene settings.
5. Generate single visual direction and a scene-visual mapping. Reusing a hero portrait for every story scene without a narrative reason is a quality failure.
6. **AUTO_SELECTED**: run the same-copy review, visual check and critical review without user; explicitly record this is model-selected, not user-approved. Whenever possible use a separate evaluator with no producer conclusion; if unavailable, mark `SELF_REVIEW_ONLY` and apply stricter test evidence.
7. Build only after producing required brief/copy/scene artifacts.
8. Stop or hand off as `LOCAL_CANDIDATE` when any P0 or required device check is unresolved. Do not call a P0 FAIL a success just because some screens render.

## Self-review evidence (at every gate)
`gate_id | required evidence | observation | assessor | status(PASS/FAIL/BLOCKED/UNTESTED) | path to proof`

Self-ratings are diagnostic notes; an external independent evaluation should challenge them. No numeric overall quality score unless grounded in specific criteria.

## Preventing assumption drift
The site, final card, brief, README and QA report must all use the same names, ages, venue and date. If changed after generation, rerun all checks. Public demos should say "fictional illustration" and must not accidentally include private reference images.

## Non-autonomous constraints
The Skill does not itself grant image creation, local execution, git credentials, browser automation or real-device access. A tool-less agent must return a truthful partial deliverable with BLOCKED states, rather than inventing success.
