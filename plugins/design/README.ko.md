# design

[English](README.md) · [전체 설치 안내](../../README.ko.md)

| 요청 예시 | 적용 스킬 | 결과 |
| --- | --- | --- |
| 정산 앱의 디자인 기준과 토큰을 정해 줘 | [design-init](skills/design-init/SKILL.md) | 제품별 [DESIGN.md](skills/design-init/assets/DESIGN.md)와 테마 |
| 결제 카드의 간격과 자간을 제품 기준에 맞춰 줘 | [design-system](skills/design-system/SKILL.md) | 기존 토큰을 사용한 UI 변경과 검증 |
| 좁은 화면에서 제목이 잘리는지 확인해 줘 | [design-review](skills/design-review/SKILL.md) | 실제 화면과 기준 비교, 검토 전용이면 수정 생략 |

## 로컬 설치

저장소 루트에서 실행한다. 같은 이름의 스킬이 있으면 기존 경로를 유지한다.

```bash
for base in "$HOME/.agents/skills" "$HOME/.claude/skills"; do
  mkdir -p "$base"
  for skill in design-init design-system design-review; do
    target="$base/$skill"
    if [ ! -e "$target" ] && [ ! -L "$target" ]; then
      ln -s "$PWD/plugins/design/skills/$skill" "$target"
    fi
  done
done
npm ci --prefix plugins/design/skills/design-review --ignore-scripts
```

새 세션부터 Codex와 Claude Code가 같은 파일을 읽는다. 자동 선택을 보완하려면 두 도구가 읽는 지침에 다음 규칙을 추가한다.

> 제품의 디자인 기준과 초기 토큰을 정할 때 design-init을 읽는다. UI를 만들거나 수정하기 전에 design-system을 읽는다. 변경 후와 화면 검토 요청에는 design-review를 적용한다. 정적 검토와 읽기 전용 요청을 지킨다. UI와 무관한 작업은 제외한다.

## Claude Code 마켓플레이스 설치

플러그인이 원격에 배포된 후에는 Claude Code에서 아래 명령으로도 설치할 수 있다. 같은 스킬을 로컬 링크와 중복 설치하지 않는다.

```text
/plugin marketplace add eyedroot/marketplace
/plugin install design@eyedroot
```

플러그인으로 설치하면 스킬 이름에 `design:`이 붙는다. 프로젝트에 Playwright가 있으면 그대로 사용한다.

## 웹 검사

[검사 명령과 규칙 형식](skills/design-review/web.md)을 참고한다. 로컬 설치 후 Chrome과 Node.js 20 이상이 있는 환경에서 다음 명령으로 검사 도구를 테스트한다.

```bash
node plugins/design/tests/check-web.test.cjs
```
