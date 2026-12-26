# bullet-style

[English](README.md) · [마켓플레이스](../../README.ko.md)

[bullet-notes](skills/bullet-notes/SKILL.md)는 나중에 다시 볼 회의록, 업무 기록, 보고서, 기술 노트를 한국어로 정리합니다. 스킬 지침은 영어로 작성했습니다.

## 사용 예시

> $bullet-style:bullet-notes 이 오류를 해결한 과정을 Obsidian에 붙여 넣을 노트로 정리해 줘. 실패한 방법과 최종 조치를 선택한 이유도 남겨 줘.

## 출력 예시

```markdown
- 설치 실패 원인은 **Python 3.12 표준 라이브러리에서 빠진 `distutils`**
  - 일부 패키지가 빌드 중 `distutils`를 불러옴
    - 빌드 환경에 대체 모듈이 없음
  - `pip install` 실행 중 `ModuleNotFoundError` 발생
- 대응 방법
  - 해당 빌드 도구 업데이트
  - `setuptools`에 포함된 `distutils` 사용 가능 여부 확인
```

## 작성 기준

- 결론을 먼저 쓰고, 근거와 예외는 해당 항목 아래에 들여씁니다. 깊이가 4단계 이상이면 소제목으로 나눕니다.
- 한 줄에 사실 1개를 담고 ‘~함’, ‘~임’, ‘~했음’처럼 짧게 끝냅니다. 외부 공유용 보고서는 합니다체를 쓸 수 있습니다.
- 명령어와 코드는 원문을 유지합니다. 나중에 필요한 맥락을 남기고, 마지막에 결론을 반복하지 않습니다.
- 과도한 동의나 칭찬, 작업 시간 추정은 피합니다. 이모지는 사용자가 요청했거나 직전 메시지에 쓴 경우에만 허용합니다.

## 설치와 호출

Claude Code에서 설치할 때는 다음 명령을 실행합니다.

```text
/plugin install bullet-style --marketplace eyedroot/marketplace
```

Codex에서는 `$bullet-style:bullet-notes`, Claude Code 플러그인에서는 `/bullet-style:bullet-notes`로 직접 호출합니다. 두 도구가 같은 지침을 읽으며, [Codex 설정](skills/bullet-notes/agents/openai.yaml)에서 자동 호출을 꺼 두었습니다.

노트 본문에만 이 형식을 적용합니다. 일반 대화, 코드 설명, 추천, 작업 진행 보고는 평소 말투를 유지합니다. 다른 팀이 읽고 조치할 문서에는 [wiki-brief](../wiki-brief/README.ko.md)가 적합합니다.
