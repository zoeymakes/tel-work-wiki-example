# TEL Work Wiki

**AI가 관리해주는 나의 업무·지식 위키** — 클론해서 바로 쓰는 스타터 키트입니다.

회의록, 스크랩, 메신저 대화, 개인 메모처럼 흩어진 자료를 AI가 읽고, 구조화된 마크다운 위키로 통합해 유지합니다. 질문하면 원본 더미가 아니라 이 위키에서 답을 꺼내고, 자료가 쌓일수록 답이 좋아집니다. [Karpathy의 LLM Wiki 패턴](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)을 한국어 사용자·비개발자가 바로 체험할 수 있게 구현했습니다.

## 1분 시작

```bash
git clone https://github.com/zoeymakes/tel-work-wiki-example.git
cd tel-work-wiki-example
claude
```

Claude Code가 열리면:

```txt
위키 세팅해줘
```

나머지는 AI가 안내합니다. 바로 체험하고 싶으면 `00_inbox 정리해줘` 한 마디로 샘플 데이터가 위키로 변하는 걸 볼 수 있습니다. **15분 실습 시나리오는 [GUIDE.md](GUIDE.md)에 있습니다.**

## 무엇이 들어 있나

- **스킬 7종** (`.claude/skills/`) — 지식의 생애주기를 따라 설계된 다섯 개의 동사 + 2종:

  | 한 마디 | 스킬 | 하는 일 |
  |---|---|---|
  | "기록해줘" | capture | 인박스에 원형 보존 |
  | "정리해줘" | weave | 위키로 통합 (기존 페이지 강화 우선, 모순 플래그) |
  | "위키에서 찾아줘" | recall | 위키 근거로 답변, 좋은 답은 재저장 |
  | "위키 점검해줘" | tend | 죽은 링크·모순·방치 페이지 손질 |
  | "브리핑 만들어줘" | harvest | 보고서·요약 산출 |
  | "같이 생각해보자" | sparring | 과거의 나(위키)를 링에 세우는 사고 스파링 |
  | "위키 세팅해줘" | setup-wiki | 최초 1회 온보딩 |

- **서브에이전트 2종** (`.claude/agents/`) — 대량 정리 전담 `archivist`, 전수 감사 전담 `auditor`
- **샘플 데이터** (`00_inbox/`) — 가상의 콘텐츠 담당자가 보낸 일주일. 정리→질문→모순 발견→브리핑까지 한 사이클을 체험할 수 있게 설계
- **운영 규약** — `CLAUDE.md`(AI의 행동 규칙) · `SCHEMA.md`(분류 기준과 문서 규약) · `scripts/check_wiki.py`(구조·링크 기계 검사)

## 폴더 구조

```txt
00_inbox/      # 아직 판단하지 않은 새 자료 (capture가 넣고 weave가 비움)
10_sources/    # 원본 보존 (불변 — AI는 읽기만)
20_concepts/   # 반복해서 설명하게 되는 개념
30_entities/   # 사람, 팀, 도구, 시스템
40_projects/   # 진행 중인 일, 결정사항
50_playbooks/  # 반복 업무 절차
60_questions/  # 자주 나올 질문과 답
70_briefings/  # 위키에서 거둔 보고서·요약
index.md       # 위키 전체 카탈로그 (AI의 첫 진입점)
log.md         # 무슨 일이 있었는지 시간순 장부
```

세 겹 구조입니다: **원본(불변) → 위키(AI가 소유) → 규약(CLAUDE.md/SCHEMA.md)**. 사람은 자료를 고르고 질문을 던지고, AI가 나머지 정리를 전부 맡습니다.

## Credits

- [Andrej Karpathy — LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) — 핵심 패턴 (ingest / query / lint, index와 log)
- [Claudesidian](https://github.com/heyitsnoah/claudesidian), [Do Better Workspace](https://github.com/minsni/do-better-workspace) — PKM 스타터 키트 선례로부터 영감

스킬과 구조는 이 저장소에서 새로 설계했습니다. 자유롭게 쓰고 고치세요 (MIT).
