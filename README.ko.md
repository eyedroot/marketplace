# eyedroot 마켓플레이스

[English](README.md) · [소프트웨어 기본 기능](plugins/software/README.ko.md) · [설치](#설치)

Claude Code와 Codex에서 함께 쓰는 스킬 모음입니다. 새 앱을 만들 때마다 파일 검색, 언어 설정, 화면 모드(라이트·다크·시스템), 업데이트 확인을 다시 설명하지 않아도 되도록 `software:app-defaults`에 공통 기준을 정리했습니다. 앱의 기능은 software가, 디자인 기준과 화면 검증은 design이 맡습니다.

[![데스크톱과 모바일의 기본 기능 비교](plugins/software/assets/app-defaults.png)](plugins/software/README.ko.md)

[X 공유용 PNG](plugins/software/assets/app-defaults.png) · [편집용 SVG](plugins/software/assets/app-defaults.svg) · [영문 게시글 초안](plugins/software/README.md#x-post)

## 플러그인

| 플러그인 | 스킬 또는 명령 | 용도 |
| --- | --- | --- |
| [software](plugins/software/README.ko.md) | app-defaults | 데스크톱과 모바일의 기본 기능, 다국어, 설정, 업데이트 |
| [design](plugins/design/README.ko.md) | design-init, design-system, design-review | 디자인 기준 수립, 화면 구현, 렌더링 검증 |
| [bullet-style](plugins/bullet-style/README.ko.md) | bullet-notes | 명시적으로 요청한 한국어 노트를 항목과 들여쓰기로 정리 |
| [wiki-brief](plugins/wiki-brief/README.ko.md) | wiki-brief | 명시적으로 요청한 위키 문서를 독자와 목적에 맞게 요약 |
| [note-writing](plugins/note-writing/README.ko.md) | note-writing | Quiet과 Obsidian에서 읽을 수 있는 노트와 도해 작성 |
| [with-codex](plugins/with-codex/README.ko.md) | /with-codex:with-codex | Claude Code가 수행한 작업을 Codex에서 교차 검토 |

## 설치

### Claude Code 마켓플레이스

플러그인이 GitHub에 공개된 뒤 Claude Code에서 실행합니다. 다른 플러그인을 설치하려면 software를 원하는 이름으로 바꾸세요.

```text
/plugin marketplace add eyedroot/marketplace
/plugin install software@eyedroot
```

새 세션에서 `/software:app-defaults 맥용 마크다운 편집기를 만들어 줘.`처럼 호출합니다.

### 로컬 설치

저장소 루트에서 실행하면 Codex와 Claude Code가 같은 스킬을 읽습니다. 이미 마켓플레이스에서 설치한 도구는 목록에서 빼세요. 기존 파일과 링크는 그대로 둡니다.

```bash
for base in "$HOME/.agents/skills" "$HOME/.claude/skills"; do
  mkdir -p "$base"
  target="$base/app-defaults"
  if [ ! -e "$target" ] && [ ! -L "$target" ]; then
    ln -s "$PWD/plugins/software/skills/app-defaults" "$target"
  fi
done
```

새 세션에서 스킬 목록을 확인하세요. 이 저장소를 연결한 Codex에서는 `$software:app-defaults`, Claude Code에서는 `/app-defaults`로 호출합니다. 다른 스킬은 `plugins/<플러그인>/skills/` 아래의 해당 폴더를 연결합니다. 웹 화면 검사에 필요한 설정은 [디자인 설치 안내](plugins/design/README.ko.md)를 참고하세요.

자동 선택 여부는 도구와 요청 문구에 따라 달라집니다. 매번 적용하려면 프로젝트의 AGENTS.md나 CLAUDE.md에 다음 규칙을 추가하세요.

> 데스크톱이나 모바일 앱을 새로 만들거나 검토할 때 app-defaults를 읽는다. 기존 기능을 수정할 때는 요청 범위에 해당하는 플랫폼 지침만 적용한다.

특정 프로젝트에서만 쓰려면 해당 프로젝트의 `.agents/skills/` 아래에 연결합니다. Claude Code에서 로컬 마켓플레이스를 시험하려면 같은 스킬을 중복으로 연결하지 말고 `/plugin marketplace add /absolute/path/to/marketplace`를 사용하세요.

## 저장소 구조

[마켓플레이스 목록](.claude-plugin/marketplace.json)에서 플러그인별 `.claude-plugin/plugin.json`을 찾을 수 있습니다. 두 도구가 공유하는 영문 지침은 `skills/<이름>/SKILL.md`, Codex 전용 호출 정책은 `agents/openai.yaml`, Claude Code 전용 명령은 `commands/`에 있습니다.

[Claude Code 플러그인](https://code.claude.com/docs/en/plugin-marketplaces) · [Codex 스킬](https://developers.openai.com/codex/skills/) · [MIT 라이선스](LICENSE)
