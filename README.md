# AUREON Occasion Experience Studio — Agent Skill

**A reusable design-to-delivery workflow for AI-assisted occasion experiences.**

Built from practical personal and fictional pilots. The workflow turns a brief into tiered deliverables, reviewable production artifacts, and evidence-based acceptance checks. It is a portable Agent Skill, not an inference model, commercial SaaS, or automatically executing service.

## Three delivery tiers

| Tier | Outcome |
|---|---|
| CARD | A validated, saveable visual card with editable source |
| STORY | An interactive story with scene mapping and responsive delivery |
| CAMPAIGN | A branded activation design with localization and a measurement schema; no fabricated ROI |

## How it works

Brief & facts → assumptions ledger → copy/visual approval → implementation → static + browser QA → qualified release status.

## Run the local validation

From the repository root:

```bash
python3 .agents/skills/aureon-occasion-experience/scripts/validate_skill.py
python3 .agents/skills/aureon-occasion-experience/scripts/qa_guard.py --self-test
```

For runtime QA, install Python Playwright and Chromium, prepare the site and adapt the example QA contract to its selectors. Read the [skill instructions](.agents/skills/aureon-occasion-experience/SKILL.md) and [skill README](.agents/skills/aureon-occasion-experience/README.md).

## Evidence

- Structure validation and static negative-case self-test run successfully in this candidate's preparation environment.
- The original internal repository recorded a successful CI run for V1.2, including validation and static QA checks. The public repository's [first GitHub Actions run](https://github.com/richyi833-bit/aureon-agent-skills/actions/runs/52507645105) also passed both structure validation and the static negative-case self-test.
- Candidate evidence is not real-device certification. Report unavailable runtime/device checks as UNTESTED or BLOCKED.

The [anonymized case study](.agents/skills/aureon-occasion-experience/portfolio/anonymized-case-study.md) describes a mobile media reliability problem and the workflow learned from it without distributing the original website or personal media.

## Disclosure boundaries

No private photographs, letters, audio assets, actual customer data, paid-user metrics, or unsupported ROI claims are bundled. The standalone repository uses one canonical skill directory; the internal duplicate layout is not included. No open-source license has been granted.
