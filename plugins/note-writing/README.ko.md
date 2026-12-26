# note-writing

[English](README.md) · [설치 방법](../../README.ko.md)

- Quiet과 Obsidian에서 함께 읽을 마크다운 노트를 작성하는 플러그인
- 본문은 마크다운으로, 도해는 자립형 SVG 원본을 PNG로 변환해 임베드
- 0.3.0에서 `obsidian-notes`를 이 이름으로 바꾸고 Quiet 기준으로 다시 정리함

## 앱별 표시 방식

- 노트 앱마다 그림과 HTML을 다루는 방식이 다름
  - Quiet은 SVG 임베드를 그림으로 그리지 않고 `![[…svg]]` 글자를 그대로 보여 줌
  - Quiet은 본문의 HTML을 코드 블록으로 표시함
  - Obsidian은 읽기 모드에서 노트 안의 `<style>` 태그를 제거해 CSS 변수를 쓰는 인라인 SVG가 검게 보임
- 두 앱 모두 PNG와 마크다운 본문을 표시함

## 노트 작성 방식

- 본문은 마크다운
  - 표는 마크다운 표, 강조 박스는 콜아웃, 코드는 코드블록
  - 단순한 순서도는 Mermaid 코드 블록
- 도해는 SVG 원본과 PNG 한 쌍
  - SVG 원본은 내부 `<style>`에 색 변수를 가진 자립형 파일
  - `svg_to_png.py`가 변수를 실제 색으로 풀어 PNG로 변환 (`rsvg-convert`는 CSS 변수를 해석하지 못함)
  - 노트에는 `![](Attachments/그림.png)`로 임베드하고 SVG는 같은 폴더에 같은 이름으로 보관
- Quiet 라이브러리는 `quiet` 명령으로 쓰고 `quiet render`로 화면을 확인

## 스킬의 적용 범위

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

## 한글 강조 문법

괄호로 끝나는 단어 뒤에 조사를 붙이면 Quiet과 Obsidian의 표시가 달라질 수 있습니다. Quiet은 `**범위(scope)**는`을 굵게 표시하지만 Obsidian에서는 별표가 그대로 보입니다. `**범위(scope)는**`처럼 조사까지 강조하면 두 앱에서 모두 굵게 표시됩니다.

## 도해 작성과 검사 도구

[스킬 폴더](skills/note-writing)에서 실행합니다. SVG 골격을 만든 뒤 예시 문구와 `aria-label`을 실제 내용으로 바꿉니다. PNG로 변환한 그림을 열어 잘린 선이나 겹치는 글자가 없는지 확인하고, SVG와 PNG를 노트 첨부 폴더로 복사합니다.

| 스크립트 | 역할 |
|---|---|
| `svg_scaffold.py` | 자립형 SVG 골격 생성 (테마 변수, 배경, 화살촉, 텍스트 클래스) |
| `svg_to_png.py` | SVG의 CSS 변수를 실제 색으로 풀어 PNG로 변환 (`rsvg-convert` 필요) |
| `extract_svg.py` | HTML의 인라인 SVG를 자립형 파일로 추출 (원본 CSS 변수를 SVG 안으로 이관) |
| `check_note.py` | 노트의 첨부 파일 경로, Quiet의 SVG 임베드, PNG와 SVG의 수정 시각, SVG 자체 정의, 강조 문법, frontmatter 검사 |

```bash
# 시퀀스 도해 골격 생성
python3 scripts/svg_scaffold.py --out /tmp/work/flow.svg --kind sequence \
  --roles "사용자,Claude,인증 서버,API"

# PNG로 변환 (다크 테마는 --theme dark)
python3 scripts/svg_to_png.py /tmp/work/flow.svg

# 기존 HTML의 인라인 SVG 추출
python3 scripts/extract_svg.py 원본.html --out-dir /tmp/work --prefix topic-fig

# 노트 저장 후 검증
python3 scripts/check_note.py "<라이브러리>/폴더/노트.md"
```

- `svg_to_png.py`는 `rsvg-convert`를 호출함. macOS는 `brew install librsvg`로 설치

## 참고 문서

- [references/quiet.md](skills/note-writing/references/quiet.md)
  - Quiet에 노트를 쓰는 순서와 확인된 렌더링 동작 (quiet 0.2.15, 2026-12-21 확인)
  - frontmatter를 `quiet props`로 넣는 방법, 그림과 링크의 함정
- [references/obsidian.md](skills/note-writing/references/obsidian.md)
  - 콜아웃 13종, 임베드 변형, frontmatter 관례
  - 읽기 모드에서 사라지는 태그 목록, CSS 스니펫 작성 규칙
- [references/svg-patterns.md](skills/note-writing/references/svg-patterns.md)
  - 비교형 · 시퀀스형 · 구조형 도해의 좌표 설계와 예시
  - 검은 박스 · 폰트 · XML 주석 등 자주 겪는 문제

## 설치

[마켓플레이스 설치 안내](../../README.ko.md)에 따라 `note-writing`을 설치합니다. Claude Code에서 예전 `obsidian-notes@eyedroot`를 쓰고 있다면 `/plugin uninstall obsidian-notes@eyedroot`로 먼저 제거합니다.
