# Quality gates and release criteria (V1.2)

## Severity and permission
P0 = broken critical journey, uncaught JS exception in that journey, wrong named person/date, misleading saved image, missing critical resource, exposed private data, or fabricated QA. All P0s block RELEASE_READY and publication without explicit warning.
P1 = text/CTA clipped on target mobile viewport, unreadable type, major photo crop, promised no-JS fallback not scrollable, or significant unexplained image lag. Fix before claiming a target device/channel is accepted.
P2 = cosmetic polish, minor animations and optional noncritical decorations. May enter backlog with acknowledgment.

## Required before-and-after proof
| Gate | Evidence | Failure should do |
|---|---|---|
| G0 factual brief | Assumptions ledger; names/date/venue consistent | FAIL if internally contradictory |
| G1 story | Non-generic scenes, character continuity, 1:1 story-to-visual map | FAIL if visually repetitive without reason |
| G2 visual & CJK | Crop proofs, glyph zoom, logo reference, source and exported 3:4 card | FAIL on spelling/glyph defect |
| G3 static engineering | `qa_guard.py` report, asset paths, script syntax check when available | FAIL on missing critical resource or fake assertion |
| G4 browser journey | Playwright report for ALL scenes, no pageerror/console errors, all CTA reachable | FAIL on any runtime exception |
| G5 mobile layout | 320/390/430px screenshots, heading/CTA bounding rectangles, no hidden overflow | FAIL if key text/button outside usable area |
| G6 fallback | No-JS long page actually scrolls IF promised; error and retry UI work | FAIL if claimed fallback unusable |
| G7 media | Preload measured, audio click-to-audible, final PNG save/open/parity | UNTESTED until exercised, FAIL on wrong file |
| G8 independent review | A separate evaluation pass or written adversarial self-review; negative fixture | Self review is NOT independent |
| G9 release | Build, HTTPS, actual target-device pass, privacy/consent, rollback | BLOCKED for device-dependent claims without device |

## How to test the tests
1. Delete one image file in a temporary site copy: static QA must fail.
2. Add `assert x == 1 or True` in a dummy test: test-integrity guard must fail.
3. Introduce an intentional undefined variable in a critical navigation event: browser `pageerror` detector must fail.
4. Offset a heading outside a 320px viewport: browser bound check must fail.
5. Set `overflow:hidden` on a long no-JS page: no-JS scroll detector must fail.
6. Do not run injected defects on production branch or include them in shipped source.

## Strict evidence language
PASS only when executed and observed, not when a source file contains a test function. BLOCKED for inaccessible browser/network, UNTESTED for not attempted. A green GitHub Actions build establishes code deployment, NOT UX. A simulated desktop viewport is NOT Safari or WeChat. An internal click handler leading to a Blob URL is NOT proof that the PNG was saved and reopened.

## Measurements
Keep actual bytes separate from total transfer. Measure click-to-audible time, cold-cache requests, 320px clipping, client-side errors, media status. Never claim an exact percent increase without a measured baseline and after value.
