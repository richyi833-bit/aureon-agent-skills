# AI-assisted Occasion Experience — anonymized product case study

**Role:** one-person product owner, narrative/UX lead, AI-assisted implementer and release coordinator. **Status:** deployed static website, iterative post-release repairs; not a commercial SaaS and not proof of autonomous multi-agent execution.

### Challenge
Create an emotionally specific mobile gift combining authentic memories, fictional agent-styled characters, interactive gift collection, symbolic growth visuals, music and a final saveable card, while respecting user-approved story and art.

### Approach
1. Scope and storyboard: a 9-scene personal memory sequence and 10 fictional companion interactions, ending in a 3:4 visual gift.
2. Human-in-the-loop creative QA: draft narrative, approve single master and keep copy immutable during engineering fixes.
3. Static build: initial monolithic HTML embedded images/audio; real iPhone testing exposed blank first visits.
4. Performance redesign: refactor an ~21 MB inlined HTML into an ~12 KB entry file plus separate CSS/JS/media; prioritize image warmup and stable image components.
5. Media polish: investigate approximately 4.37 s audio leading silence and skip it at play; monitor real iPhone buffering.
6. Exact CJK repair: repeated generative image revisions produced a malformed name glyph; adopt deterministic localized correction and verify saved PNG matches preview.
7. Deployment: GitHub Pages, release commits, honest device/browser test boundaries.

### Evidence and limitations
This project demonstrates requirements definition, AI-assisted production, visual direction, debugging, release management, privacy awareness and workflow abstraction. ~21 MB to ~12 KB refers ONLY to entry HTML, not full page transfer savings. User reported mobile first visits improved; no standardized latency distribution, paying users, uplift, adoption counts, or claims that 10 autonomous AI agents independently built the experience. The 10 companions were fictional story characters.

### Improvement backlog
Three independent test scenarios (personal CARD, STORY, B2B CAMPAIGN); actual creator-hours, number of creative reworks, defect counts, cold-load and audio latency, repeatability and satisfaction. Publish proof only with consent and original media removed.

### Safe-to-share boundary
Only generic Skill source and this de-identified case description should be linked in an AI role portfolio. The actual website contains identifiable private photographs and should not be advertised as openly reusable project data.
