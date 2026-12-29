# AUREON Occasion Experience Studio · V1.2

**Automate the repeatable. Preserve the personal. Verify what matters.**

Human-in-the-loop or explicitly permitted autonomous evaluation of CARD, STORY and CAMPAIGN experiences. Works as a portable `SKILL.md` workflow for AI assistants that load project skills. Copying it to GitHub does **not** automatically execute it.

## What changed since V1.1
Two cross-platform wedding pilots exposed missing runtime exception checks (WorkBuddy's undeclared `cardPreloaded`), unreadable/clipped 320px content, a broken no-JS fallback, an always-true test assertion in the ChatGPT demo, repeated visual scenes and incomplete true-download verification. V1.2 turns these observations into mandatory gates and executable QA utilities.

## Tier → deliverables
| Tier | Request | Output | Limit |
|---|---|---|---|
| CARD | Single card, invite, festival greeting | locked copy, sample, deterministic final PNG, editable source, quality record | Do not generate an unnecessary microsite |
| STORY | Interactive wedding/birthday/graduation | six/equivalent scene story, distinct scene-visual map, responsive site, saveable card, QA + deploy candidate | A functioning app still needs real-device acceptance |
| CAMPAIGN | B2B celebration, seasonal activations | audience/locale variants, brand landing page or cards, opt-in CTA and measurement schema | Do not fabricate conversion/ROI |

## Usage prompt — with approval
```text
Read .agents/skills/aureon-occasion-experience/SKILL.md and all required references.
Mode HUMAN_REVIEW; tier STORY. Occasion: wedding. Use only provided facts.
Create brief.md, assumptions.md, characters.md, copy.md, scene-map.md and ONE visual sample; stop for review.
After approval, implement and run static + browser QA; produce a truthful acceptance report.
```

## Usage prompt — unattended experiment
```text
Read .agents/skills/aureon-occasion-experience/SKILL.md and all required references.
Mode AUTONOMOUS_EVALUATION; tier STORY. Create a fictional wedding demo.
Use fully fictional names, event facts and venue, listed in assumptions.md. No personal photos.
Do not stop for approval, but label selected art/copy AUTO_SELECTED and preserve all gate evidence.
Run static checks, browser tests (including console/pageerror, 320px clipping, no-JS if promised)
and an independent self-critique. Block release-ready status on P0/P1.
If browser or real device is unavailable, mark that check UNTESTED/BLOCKED.
Provide deployment-ready source only when honestly qualified, not a fabricated live URL.
```

## Test commands
From a project-repo root:
```bash
python3 .agents/skills/aureon-occasion-experience/scripts/validate_skill.py
python3 .agents/skills/aureon-occasion-experience/scripts/qa_guard.py --self-test
python3 .agents/skills/aureon-occasion-experience/scripts/qa_guard.py ./my-occasion-site
python3 .agents/skills/aureon-occasion-experience/scripts/qa_browser.py ./my-occasion-site --contract ./my-occasion-site/qa-contract.json --output ./my-occasion-site/qa-evidence.json
```
Browser QA requires Python Playwright and Chromium; replace `templates/browser-qa-contract.example.json` selectors with actual site selectors. Static checker PASS_STATIC_ONLY **cannot** certify runtime behavior.

## What must be proven
- `NO_JS_EXCEPTION`: every critical scene visited, no `pageerror` or critical console error.
- `VISIBLE_320`: actual headings/CTA not offscreen or clipped, not merely no horizontal overflow.
- `NO_JS`: if claimed, long content scrolls without JavaScript.
- `IMAGE/PNG`: required image loads and saved card reopens with correct glyphs.
- `QA_OF_QA`: inject a missing image, undefined runtime reference or false assertion; checks must fail.

## Release status
`DRAFT` → `LOCAL_CANDIDATE` → `DEPLOYED_NOT_DEVICE_VERIFIED` → `RELEASE_READY` only with demanded real-device checks.

Sources: two independent AI wedding demo outputs and an earlier birthday microsite. Findings are documented as pilot cases, not universal performance claims. The skill contains no private customer photo, private letter or real-person information.

Standalone portfolio candidate: the canonical skill lives at `.agents/skills/aureon-occasion-experience/`. The internal mirror and private source website are intentionally not included.
