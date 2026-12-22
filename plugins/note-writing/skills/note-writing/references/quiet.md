# Quiet에 노트 쓰기

Quiet 라이브러리에 노트를 쓸 때 걸리는 지점을 모은 문서. `quiet` 명령 전체 사용법은 quiet-md 스킬과 `quiet skill` 출력이 기준이고, 여기에는 노트 작성 흐름에서 실제로 부딪힌 것만 적음.

아래 동작은 quiet 0.2.15, macOS에서 임시 문서를 만들어 `quiet render`로 확인함(2026-12-21). Quiet 버전이 올라가 동작이 달라 보이면 같은 방법으로 다시 확인하고 이 문서를 고침.

## 목차

- [쓰기 순서](#쓰기-순서)
- [확인된 렌더링 동작](#확인된-렌더링-동작)
- [frontmatter](#frontmatter)
- [그림](#그림)
- [링크](#링크)
- [샌드박스와 권한](#샌드박스와-권한)
- [동작 재확인 방법](#동작-재확인-방법)

## 쓰기 순서

```bash
quiet ls                                              # 열린 폴더와 디스크 경로
quiet outline "폴더/비슷한 기존 노트"                  # 관례 파악
quiet new "노트 제목" --in "최상위폴더/하위/폴더" --kind md --md - < body.md
quiet props "최상위폴더/하위/폴더/노트 제목" --yaml $'title: 노트 제목\nstatus: reference\ncreated: 2026-12-21\ntags:\n  - a\n  - b'
quiet insert "…/노트 제목" --after '#12~abcd' --md '![](Attachments/topic-flow.png)'
quiet render "…/노트 제목" --png --out /tmp/work/render.png
```

- 기존 폴더의 노트가 `.md`면 `--kind md`로 만듦. 기본값은 Quiet 자체 형식(`.xml`)이라 Obsidian에서 열리지 않음
- 쓰기가 끝났다는 근거는 `created …` 또는 `saved … rev OLD → NEW` 출력뿐임
- 블록 참조(`#12~abcd`)는 문서가 바뀌면 달라짐. 삽입·삭제·이동 뒤에는 `quiet outline`이나 `quiet blocks`로 다시 읽음
- 수정할 때마다 버전이 1건씩 쌓임. 블록 여러 개를 지우거나 옮길 때는 `quiet run` 스크립트 1회로 묶음

## 확인된 렌더링 동작

| 본문에 쓴 것 | Quiet의 표시 |
|---|---|
| `![](Attachments/x.png)` | 그림. 저장 시 `![[Attachments/x.png]]`로 바뀜 |
| `![[Attachments/x.png\|300]]` | 폭 300의 그림 |
| `![[Attachments/x.svg]]` | 글자 그대로 표시. 그림 블록이 되지 않음 |
| `![](Attachments/x.svg)` | 그림 블록이 되지만 경로가 `../../Attachments/…`로 바뀌어 "파일을 찾을 수 없습니다" 표시 |
| `> [!warning] 제목` | 아이콘과 색이 있는 콜아웃 |
| `> [!danger]` (제목 없음) | 콜아웃은 되지만 제목 줄이 비고 첫 본문 줄이 제목 자리에 옴 |
| `> [!tip]- 제목` | 펼쳐진 콜아웃. 접힘 여부는 render 결과로 확인하지 못함 |
| ` ```mermaid ` 코드 블록 | 도해 |
| `<div style="…">…</div>` | HTML 코드 블록 |
| `**범위(scope)**는` | 굵게 표시 (Obsidian은 굵게 표시하지 않음) |
| 본문 맨 앞의 `---` frontmatter 블록 | 구분선, 문단, 목록으로 풀려 본문에 들어감 |

## frontmatter

`quiet new --md`와 `quiet insert --md`는 본문 마크다운만 받음. frontmatter는 문서를 만든 뒤 `quiet props`로 넣음.

```bash
quiet props "문서" --yaml $'title: 제목\nstatus: reference\ncreated: 2026-12-21\ntags:\n  - catenoid\n  - vod'
quiet props "문서" --set status=archived      # 한 항목만 바꿀 때
quiet props "문서" --add tags=cdn             # 목록에 1건 추가
```

저장된 `.md` 파일 맨 앞에 `---` 블록으로 들어가므로 Obsidian에서도 같은 속성으로 읽힘.

실수로 본문에 넣었다면 `quiet blocks 문서`로 앞쪽의 divider, text, bullet 블록을 확인해 지우고 `quiet props`로 다시 넣음.

## 그림

- 임베드는 PNG만 씀. SVG는 원본으로 같은 폴더에 같은 이름으로 둠
- 첨부 폴더는 노트와 같은 폴더의 `Attachments/`(기존 이름이 있으면 그것). 그림 파일은 `quiet` 명령이 아니라 파일 복사로 넣음
- 그림을 넣은 뒤 `quiet blocks 문서`에서 그 블록이 `image`로 나오는지 봄. `text`로 나오면 그림으로 인식되지 않은 것임
- 그림 블록 위치는 그 그림이 설명하는 문단 바로 아래에 둠. 절 제목 바로 아래에 넣으면 도입 문장보다 그림이 먼저 나옴

```bash
quiet insert "문서" --after '#9~9pn3' --md '![](Attachments/topic-compare.png)'
quiet move "문서#9~vzt2" --after '#10~9pn3'      # 위치를 옮길 때
```

## 링크

- `[[노트 제목]]`은 문서가 속한 최상위 폴더에서 먼저 찾고, 그다음 다른 폴더에서 찾음
- 같은 제목의 노트가 2개 이상이면 `error[ambiguous]`로 문서 생성 전체가 실패함. 오류가 후보 경로를 나열하므로 `[[폴더/하위/노트 제목|노트 제목]]`으로 고쳐 다시 실행함
- 링크할 노트가 실제로 있는지는 `quiet find "제목 일부"`나 `quiet ls --paths`로 먼저 확인함

## 샌드박스와 권한

Quiet 라이브러리는 작업 중인 저장소 밖(iCloud 폴더 등)에 있는 경우가 많음. 샌드박스 안에서 `quiet new`가 `error[io]: Operation not permitted`로 실패하면 샌드박스가 쓰기를 막은 것이므로, 사용자가 요청한 저장에 한해 그 명령만 샌드박스 밖에서 다시 실행하고 그 사실을 알림. 읽기(`quiet ls`, `outline`, `read`, `find`)는 샌드박스 안에서 동작함.

## 동작 재확인 방법

Quiet이 무엇을 어떻게 그리는지 확실하지 않으면 임시 문서로 확인함.

```bash
quiet new "zz-render-probe" --in "최상위폴더/작업 폴더" --kind md --md - < probe.md
quiet render "최상위폴더/작업 폴더/zz-render-probe" --png --out /tmp/work/probe.png
quiet rm "최상위폴더/작업 폴더/zz-render-probe"       # 휴지통으로 이동
```

임시 문서와 함께 넣은 시험용 그림 파일도 끝나면 지움. 확인한 결과가 위 표와 다르면 표를 고치고 확인한 quiet 버전과 날짜를 문서 머리말에 갱신함.
