from pathlib import Path
import json, re

root=Path(__file__).resolve().parents[1]
items=json.loads((root/'catalog.json').read_text())
cases=json.loads((root/'evaluations/cases.json').read_text())
names={x['name'] for x in items}

assert len(items)==len(names)==30
assert {x['skill'] for x in cases}==names and len(cases)==30
assert {p.parent.name for p in (root/'skills').glob('*/SKILL.md')}==names

for required_file in [
    root/'docs/prompt-engineering-standard.md',
    root/'templates/prompt-brief.md',
    root/'evaluations/prompt-quality-checklist.md',
]:
    assert required_file.exists(), required_file

contract=(root/'docs/operating-contract.md').read_text()
assert 'CREATE' in contract and 'RTF' in contract
assert 'Evidence' in contract and 'Quality gate' in contract

for x in items:
    p=root/x['path']
    t=p.read_text()
    assert t.startswith('---\nname: '+x['name']+'\n')
    assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',x['name'])
    assert x['next'] in names
    for heading in ['Inputs','Procedure','Constraints','Prompt discipline','Output contract','Evaluation and handoff','Example / regression case']:
        assert '## '+heading in t,(p,heading)
    assert 'RTF' in t and 'CREATE' in t
    assert 'reverse interaction' in t.lower()
    assert 'draft' in t.lower() and 'revise' in t.lower()

print('PASS: 30 skill files, 30 evaluation cases, prompt standard, quality gate, valid handoffs and required sections.')
