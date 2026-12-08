# wiki-brief

- 작업 결과·조사 내용·API 변경을 다른 사람이 읽을 Wiki 공유 문서로 정리하는 plugin
- 일반 대화의 기본 답변 형식으로 자동 적용하지 않고, 스킬을 명시적으로 호출한 문서 산출물에만 적용

## 핵심 특징

- 독자 기준 선별
  - 독자 1부류와 독자가 문서를 읽고 할 일을 먼저 정함
  - 독자가 다른 곳을 열어야 뜻을 알 수 있는 정보는 빼거나 풀어 씀
  - 커밋 해시, 파일 경로, 설정 키, 로그, 조사 과정은 기본으로 뺌
- 표와 bullet 중심의 짧은 구성
  - 같은 축의 값은 표, 표 아래 bullet은 표가 뜻하는 것만
  - bullet 1줄에 사실 1개, depth 3 이하
- 뺀 항목 보고
  - 문서와 별도로 뺀 항목 목록을 대화에 보여 줌
  - 되살릴 항목만 고르면 됨

## 포함된 skill

- `wiki-brief`
  - 적용 영역
    - 다른 팀을 위한 적용 가이드
    - API 개발 안내서
    - 조사 결과와 개선 의견
    - 스펙 변경 정리

## bullet-style과의 차이

- `bullet-notes`
  - 개인 보관용 노트
  - 충분히 풀어서 기록
- `wiki-brief`
  - 다른 사람이 읽을 공유 문서
  - 독자에게 필요한 것만 남김

## SKILL.md 위치

- 경로
  - `skills/wiki-brief/SKILL.md`
  - `skills/wiki-brief/references/examples.md`: 문서 유형별 골격과 선별 전후 예시
- 호환
  - claude-code와 codex 양쪽에서 동일한 SKILL.md를 사용
  - codex에서는 `agents/openai.yaml`로 암묵적 호출을 끄고 명시적 호출만 허용
  - 다른 스킬에 의존하지 않음
