from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
required = [
    'README.md',
    'CLAUDE.md',
    'SCHEMA.md',
    'index.md',
    '00_inbox',
    '10_sources',
    '20_concepts',
    '30_entities',
    '40_projects',
    '50_playbooks',
    '60_questions',
    '70_briefings',
]
missing = [p for p in required if not (ROOT / p).exists()]
if missing:
    print('Missing required wiki paths:')
    for p in missing:
        print('-', p)
    sys.exit(1)

schema = (ROOT / 'SCHEMA.md').read_text(encoding='utf-8')
for folder in ['00_inbox/', '10_sources/', '20_concepts/', '30_entities/', '40_projects/', '50_playbooks/', '60_questions/', '70_briefings/']:
    if folder not in schema:
        print(f'SCHEMA.md does not mention {folder}')
        sys.exit(1)

print('OK: TEL Work Wiki example structure is ready.')
