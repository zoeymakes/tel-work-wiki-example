# TEL Work Wiki Example

TEL AI/AX 워크샵에서 사용하는 **Work Wiki 예제 저장소**입니다.

이 저장소는 웹사이트가 아니라, 회의록·정책·고객 질문·프로젝트 결정사항처럼 흩어진 업무 자료를 AI가 다시 읽고 활용할 수 있는 Markdown Wiki 구조로 정리해보는 실습 키트입니다.

## 1분 시작

```bash
git clone https://github.com/zoeymakes/tel-work-wiki-example.git
cd tel-work-wiki-example
claude
```

Claude Code가 열리면 아래처럼 입력합니다.

```txt
00_inbox 안의 자료를 읽고 SCHEMA.md 기준으로 Work Wiki에 정리해줘.
원본은 보존하고, 반복해서 쓸 개념/프로젝트/절차/질문을 분리해줘.
마지막에는 새로 만든 문서, 업데이트한 문서, 사람이 확인해야 할 부분을 알려줘.
```

## 폴더 구조

```txt
tel-work-wiki-example/
  README.md
  CLAUDE.md
  SCHEMA.md
  index.md

  00_inbox/      # 아직 판단하지 않은 새 자료
  10_sources/    # 원본 자료 보존
  20_concepts/   # 반복해서 설명하는 개념
  30_entities/   # 사람, 팀, 도구, 시스템
  40_projects/   # 진행 중인 일, 결정사항, 산출물
  50_playbooks/  # 반복 업무 절차
  60_questions/  # 자주 묻는 질문과 답변 후보
  70_briefings/  # Wiki를 읽고 만든 요약/보고서
  scripts/       # 구조 확인 스크립트
```

## 실습 순서

1. `00_inbox/example-voc.md`를 읽습니다.
2. `SCHEMA.md`에서 분류 기준을 확인합니다.
3. Claude Code에 Wiki 정리를 요청합니다.
4. 원본이 `10_sources/`에 보존됐는지 확인합니다.
5. 반복 개념이 `20_concepts/`, 절차가 `50_playbooks/`에 나뉘었는지 봅니다.
6. 마지막으로 아래 검사 명령을 실행합니다.

```bash
python3 scripts/check_wiki.py
```

## 하네스 웹팀 예제와의 관계

- 웹페이지 제작 실습: https://github.com/zoeymakes/tel-harness-web-team
- Work Wiki 실습: https://github.com/zoeymakes/tel-work-wiki-example

두 저장소는 같은 워크샵에서 쓰이지만 목적이 다릅니다. 웹팀 예제는 “AI에게 작업을 맡기는 구조”, Work Wiki 예제는 “AI가 다시 꺼내 쓸 업무 기억 구조”를 연습합니다.
