"""Work Wiki 기계 검사.

구조 누락(에러), 죽은 [[링크]](에러), index 미등재 토픽 페이지(경고),
미해결 [확인 필요](정보), 인박스 적체(정보)를 검사한다. 표준 라이브러리만 사용.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    'README.md', 'CLAUDE.md', 'SCHEMA.md', 'GUIDE.md', 'index.md', 'log.md',
    '00_inbox', '10_sources', '20_concepts', '30_entities', '40_projects',
    '50_playbooks', '60_questions', '70_briefings',
    '.claude/skills', '.claude/agents',
]

TOPIC_DIRS = ['20_concepts', '30_entities', '40_projects', '50_playbooks',
              '60_questions', '70_briefings']

errors, warnings, infos = [], [], []

# 1. 구조
for p in REQUIRED:
    if not (ROOT / p).exists():
        errors.append(f'필수 경로 없음: {p}')

# 2. 위키 페이지 수집 (.claude/, 10_sources/, _보류 제외)
pages = []
for md in ROOT.rglob('*.md'):
    rel = md.relative_to(ROOT)
    parts = rel.parts
    if parts[0] in ('.claude', '10_sources', 'scripts') or parts[0].startswith('.'):
        continue
    if any(part.startswith('_') for part in parts):
        continue
    pages.append(md)

stems = {md.stem for md in pages}

# 운영 문서는 규약 '설명서'라 예시 링크·플래그가 들어 있으므로 내용 검사에서 제외
DOC_FILES = {'SCHEMA.md', 'CLAUDE.md', 'GUIDE.md', 'README.md'}
content_pages = [md for md in pages
                 if not (md.parent == ROOT and md.name in DOC_FILES)]

# 3. 죽은 [[링크]]
link_re = re.compile(r'\[\[([^\]|#]+?)(?:[|#][^\]]*)?\]\]')
for md in content_pages:
    text = md.read_text(encoding='utf-8')
    for target in link_re.findall(text):
        name = Path(target.strip()).stem
        if name not in stems:
            errors.append(f'죽은 링크: {md.relative_to(ROOT)} → [[{target.strip()}]]')

# 4. index 미등재 토픽 페이지 (고아 후보)
index_text = (ROOT / 'index.md').read_text(encoding='utf-8') if (ROOT / 'index.md').exists() else ''
for md in pages:
    rel = md.relative_to(ROOT)
    if rel.parts[0] in TOPIC_DIRS and md.stem not in index_text:
        warnings.append(f'index.md에 등재되지 않은 페이지: {rel}')

# 5. 미해결 [확인 필요]
flags = [(md.relative_to(ROOT), md.read_text(encoding='utf-8').count('[확인 필요]'))
         for md in content_pages]
total_flags = sum(n for _, n in flags if n)
if total_flags:
    where = ', '.join(str(p) for p, n in flags if n)
    infos.append(f'[확인 필요] {total_flags}건 미해결: {where}')

# 6. 인박스 적체
inbox = [p for p in (ROOT / '00_inbox').glob('*.md')
         if not p.name.startswith('_')] if (ROOT / '00_inbox').exists() else []
if len(inbox) >= 10:
    infos.append(f'인박스 미처리 {len(inbox)}건 — "정리해줘" 실행을 권장')

for label, items in (('에러', errors), ('경고', warnings), ('정보', infos)):
    for msg in items:
        print(f'[{label}] {msg}')

if errors:
    sys.exit(1)
print(f'OK: 구조/링크 이상 없음 (페이지 {len(pages)}개, 경고 {len(warnings)}건)')
