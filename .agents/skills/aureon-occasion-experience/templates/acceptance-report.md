# Evidence-based acceptance report — V1.2

Project / version / commit:
Tier / Mode (HUMAN_REVIEW or AUTONOMOUS_EVALUATION):
User-approved or auto-selected COPY / MASTER (do not conflate):
Target devices, browser versions and privacy scope:
Test runner command + timestamp + output path:

| Gate | Expected | Observed (measured, not guessed) | Evidence path / environment | Severity | Status |
|---|---|---|---|---|---|
| G0 facts + assumptions | internally consistent | | assumptions.md | P0 | UNTESTED |
| G1 narrative-to-scene images | each scene distinct + relevant | | scene-map.md + contact sheet | P1 | UNTESTED |
| G2 CJK names and logo | exact shapes; source/export match | | zoom crop + PNG | P0 | UNTESTED |
| G3 static resources | no missing critical paths | | qa_guard JSON | P0 | UNTESTED |
| G4 runtime | no pageerror/console errors on full journey | | qa_browser JSON | P0 | UNTESTED |
| G5 320/390/430 viewport | all titles and CTAs visible/usable | | screenshots + bounding boxes | P1 | UNTESTED |
| G6 no-JS fallback if promised | long content can scroll | | disabled-JS proof | P1 | UNTESTED |
| G7 PNG actually saves | downloaded file opens and matches preview | | exported file + dimensions | P0 | UNTESTED |
| G7 audio optional | user tap audible in target time | | device recording | P1 | UNTESTED |
| G8 negative fixture | an intentional broken sample fails tests | | failure log | P0 | UNTESTED |
| G9 target device | iPhone Safari/Chrome/WeChat if in scope | | device + screenshots | P1 | UNTESTED |
| G9 release | HTTPS + commit + rollback confirmed | | url + build status | P0 | UNTESTED |

STATUS vocabulary: **PASS / FAIL / BLOCKED / UNTESTED**. A script not run is UNTESTED. A tested broken path is FAIL. Blockers disallow claims of RELEASE_READY.

## Release verdict
- `DRAFT`: incomplete artifact; `LOCAL_CANDIDATE`: source complete with outstanding device/online checks.
- `DEPLOYED_NOT_DEVICE_VERIFIED`: HTTPS exists but target-device QA not completed.
- `RELEASE_READY`: all in-scope P0/P1 passed on required environment.
- Outstanding defects, owner, rollback commit:
- Statements that may be used in an AI-job portfolio:
- Statements that must NOT be used:
