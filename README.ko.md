# eyedroot 마켓플레이스

[English](README.md) · [소프트웨어 기본 기능](plugins/software/README.ko.md) · [설치](#설치)

Claude Code와 Codex에서 함께 쓰는 스킬 모음입니다. **software** 플러그인 하나로 앱 기본 기능, 디자인 기준, 화면 구현, 시각 검증을 다룹니다. 새 앱을 만들 때는 플랫폼에 맞는 기준을 적용하고, 기존 화면을 고칠 때는 필요한 스킬만 선택합니다.

[![software 플러그인의 앱 기본 기능과 디자인 스킬 3개](plugins/software/assets/software.png)](plugins/software/README.ko.md)

[X 공유용 PNG](plugins/software/assets/software.png) · [편집용 SVG](plugins/software/assets/software.svg) · [영문 게시글 초안](plugins/software/README.md#x-post)

## 플러그인

| 플러그인 | 스킬 또는 명령 | 용도 |
| --- | --- | --- |
| [software](plugins/software/README.ko.md) | app-defaults, design-init, design-system, design-review | 앱 기본 기능, 디자인 기준, 화면 구현, 렌더링 검증 |
| [bullet-style](plugins/bullet-style/README.ko.md) | bullet-notes | 명시적으로 요청한 한국어 노트를 항목과 들여쓰기로 정리 |
| [wiki-brief](plugins/wiki-brief/README.ko.md) | wiki-brief | 명시적으로 요청한 위키 문서를 독자와 목적에 맞게 요약 |
| [note-writing](plugins/note-writing/README.ko.md) | note-writing | Quiet과 Obsidian에서 읽을 수 있는 노트와 도해 작성 |
| [with-codex](plugins/with-codex/README.ko.md) | /with-codex:with-codex | Claude Code가 수행한 작업을 Codex에서 교차 검토 |

## 설치

### Claude Code 마켓플레이스

Claude Code에서 실행합니다. 다른 플러그인을 설치하려면 software를 원하는 이름으로 바꾸세요.

```text
/plugin marketplace add eyedroot/marketplace
/plugin install software@eyedroot
```

새 세션에서 `/software:app-defaults 맥용 마크다운 편집기를 만들어 줘.`처럼 호출합니다.

### 로컬 설치

저장소 루트에서 다음 명령을 실행하면 Codex와 Claude Code에 스킬 4개를 연결합니다. 같은 스킬을 플러그인으로 이미 설치했다면 중복으로 연결하지 마세요.

```bash
bash plugins/software/link-skills.sh
```

이전 디자인 스킬 링크 중 이 저장소를 가리키는 링크만 교체합니다. 같은 이름의 다른 파일이나 링크가 있으면 변경 전에 중단합니다. 새 세션에서 Codex는 `$software:design-review`, Claude Code의 로컬 스킬은 `/design-review`로 호출합니다. [기존 설치 전환과 웹 검사](plugins/software/README.ko.md#기존-설치-전환)를 참고하세요.

특정 프로젝트에서만 쓰려면 해당 프로젝트의 `.agents/skills/` 아래에 필요한 스킬 폴더를 연결합니다. Claude Code에서 로컬 마켓플레이스를 시험하려면 `/plugin marketplace add /absolute/path/to/marketplace`를 사용하세요.

## 저장소 구조

[마켓플레이스 목록](.claude-plugin/marketplace.json)에서 플러그인별 `.claude-plugin/plugin.json`을 찾을 수 있습니다. 두 도구가 공유하는 영문 지침은 `skills/<이름>/SKILL.md`, Codex 전용 호출 정책은 `agents/openai.yaml`, Claude Code 전용 명령은 `commands/`에 있습니다.

[Claude Code 플러그인](https://code.claude.com/docs/en/plugin-marketplaces) · [Codex 스킬](https://developers.openai.com/codex/skills/) · [MIT 라이선스](LICENSE)
