#!/usr/bin/env python3
"""Validate V1.2 skill package integrity, not generated website quality."""
import ast
import json
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
required=[
    'SKILL.md','README.md','CHANGELOG.md',
    'references/use-cases-and-deliverables.md',
    'references/typography-and-image-repair.md',
    'references/autonomous-mode.md',
    'references/quality-gates.md',
    'references/pilot-failure-registry.md',
    'templates/delivery-contract.md',
    'templates/assumption-ledger.md',
    'templates/acceptance-report.md',
    'templates/browser-qa-contract.example.json',
    'scripts/qa_guard.py','scripts/qa_browser.py','scripts/validate_skill.py'
]
missing=[x for x in required if not (ROOT/x).is_file()]
if missing:raise SystemExit('FAIL missing files: '+', '.join(missing))
s=(ROOT/'SKILL.md').read_text(encoding='utf-8')
if not re.search(r'(?m)^name: aureon-occasion-experience$',s):
    raise SystemExit('FAIL wrong skill name')
for token in ('AUTONOMOUS_EVALUATION','AUTO_SELECTED','P0','P1','qa_browser.py','qa_guard.py'):
    if token not in s:raise SystemExit('FAIL missing contract marker: '+token)
for path in (ROOT/'scripts').glob('*.py'):
    ast.parse(path.read_text(encoding='utf-8'),filename=str(path))
json.loads((ROOT/'templates/browser-qa-contract.example.json').read_text(encoding='utf-8'))
print(f'PASS: {len(required)} required files, metadata, phase gates, Python syntax and JSON contract')
print('NOTE: Skill-structure check does not establish website runtime/device QA.')
