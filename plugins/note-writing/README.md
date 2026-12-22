# note-writing

- 마크다운 노트 앱(Quiet, Obsidian)의 노트를 오래 살아남는 형태로 작성하는 plugin
- 본문은 마크다운으로, 도해는 자립형 SVG 원본을 PNG로 변환해 임베드
- 0.3.0에서 `obsidian-notes`를 이 이름으로 바꾸고 Quiet 기준으로 다시 정리함

## 필요한 이유

- 노트 앱마다 그림과 HTML을 다루는 방식이 다름
  - Quiet은 SVG 임베드를 그림으로 그리지 않고 `![[…svg]]` 글자를 그대로 보여 줌
  - Quiet은 본문의 HTML을 코드 블록으로 표시함
  - Obsidian은 읽기 모드에서 노트 안의 `<style>` 태그를 제거해 CSS 변수를 쓰는 인라인 SVG가 검게 보임
- PNG 임베드와 마크다운 본문은 두 앱에서 모두 같게 보임

## 해결 방식

- 본문은 마크다운
  - 표는 마크다운 표, 강조 박스는 콜아웃, 코드는 코드블록
  - 단순한 순서도는 Mermaid 코드 블록
- 도해는 SVG 원본과 PNG 한 쌍
  - SVG 원본은 내부 `<style>`에 색 변수를 가진 자립형 파일
  - `svg_to_png.py`가 변수를 실제 색으로 풀어 PNG로 변환 (`rsvg-convert`는 CSS 변수를 해석하지 못함)
  - 노트에는 `![](Attachments/그림.png)`로 임베드하고 SVG는 같은 폴더에 같은 이름으로 보관
- Quiet 라이브러리는 `quiet` 명령으로 쓰고 `quiet render`로 화면을 확인

## 포함된 skill

- `note-writing`
  - 적용 상황
    - Quiet 라이브러리나 Obsidian vault에 노트를 만들거나 고칠 때
    - 개념 · 흐름 · 아키텍처를 그림으로 설명해야 할 때
    - 노트에서 그림이 안 보이거나 글자로 나오거나 검게 나올 때
    - HTML 문서를 노트로 옮길 때
  - 담고 있는 것
    - 라이브러리와 앱 파악, 첨부 폴더 관례
    - 끝난 작업의 기록 노트에 담을 내용과 절 순서
    - 콜아웃 · 링크 · frontmatter 작성법과 앱별 차이
    - 자립형 SVG의 필수 요소, PNG 변환, 도해 레이아웃 세 형태
    - `quiet render`와 검증 스크립트로 확인하는 절차
  - Quiet 명령 사용법 자체는 Quiet이 제공하는 `quiet-md` 스킬이 담당

## 번들 스크립트

| 스크립트 | 역할 |
|---|---|
| `svg_scaffold.py` | 자립형 SVG 골격 생성 (테마 변수, 배경, 화살촉, 텍스트 클래스) |
| `svg_to_png.py` | SVG의 CSS 변수를 실제 색으로 풀어 PNG로 변환 (`rsvg-convert` 필요) |
| `extract_svg.py` | HTML의 인라인 SVG를 자립형 파일로 추출 (원본 CSS 변수를 SVG 안으로 이관) |
| `check_note.py` | 노트 검증: 임베드 대상 존재, Quiet 라이브러리의 SVG 임베드, PNG와 SVG 원본의 선후, SVG 자립성, 강조 문법, frontmatter |

```bash
# 시퀀스 도해 골격 만들기
python scripts/svg_scaffold.py --out /tmp/work/flow.svg --kind sequence \
  --roles "사용자,Claude,인증 서버,API"

# PNG로 변환 (다크 테마는 --theme dark)
python scripts/svg_to_png.py /tmp/work/flow.svg

# 기존 HTML에서 그림만 뽑아내기
python scripts/extract_svg.py 원본.html --out-dir /tmp/work --prefix topic-fig

# 노트 저장 후 검증
python scripts/check_note.py "<라이브러리>/폴더/노트.md"
```

- `svg_to_png.py`는 `rsvg-convert`를 호출함. macOS는 `brew install librsvg`로 설치

## 참고 문서

- `references/quiet.md`
  - Quiet에 노트를 쓰는 순서와 확인된 렌더링 동작 (quiet 0.2.15, 2026-12-21 확인)
  - frontmatter를 `quiet props`로 넣는 방법, 그림과 링크의 함정
- `references/obsidian.md`
  - 콜아웃 13종, 임베드 변형, frontmatter 관례
  - 읽기 모드에서 사라지는 태그 목록, CSS 스니펫 작성 규칙
- `references/svg-patterns.md`
  - 비교형 · 시퀀스형 · 구조형 도해의 좌표 설계와 예시
  - 검은 박스 · 폰트 · XML 주석 등 자주 겪는 문제

## 설치

### Claude Code

```
/plugin marketplace add eyedroot/marketplace
/plugin install note-writing@eyedroot
```

- `obsidian-notes@eyedroot`를 쓰고 있었다면 먼저 `/plugin uninstall obsidian-notes@eyedroot`로 제거

### Codex

```bash
codex plugin marketplace upgrade eyedroot
codex plugin add note-writing@eyedroot
```

- 두 도구가 같은 `.claude-plugin/marketplace.json`과 `skills/` 구조를 읽으므로 별도 변환이 필요 없음
