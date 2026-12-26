# 웹 검사 방법

프로젝트 루트에서 Node.js 20 이상으로 실행한다. 프로젝트의 playwright 또는 playwright-core가 없으면 스킬에 설치한 playwright-core를 사용한다. 실행 경로는 현재 스킬의 SKILL.md가 있는 폴더를 기준으로 찾는다. 아래 예시는 사용자 스킬로 연결한 경우다. Chrome 대신 Playwright Chromium을 쓰려면 --channel chrome을 뺀다.

```bash
node ~/.agents/skills/design-review/scripts/check-web.cjs \
  --url http://localhost:3000 --channel chrome \
  --output ./artifacts/current --rules ./design-rules.json
```

--rules를 생략하면 문서 가로 넘침과 캡처만 검사한다. 제품 기준에 맞춰 다음 JSON을 작성한다. styles는 선택자와 일치하는 모든 요소의 계산된 CSS 값을 검사한다. alignments의 각 선택자는 요소 1개를 가리켜야 한다. 허용 오차 단위는 CSS px이다.

```json
{
  "styles": [
    {"selector": ".card", "properties": {"paddingLeft": "16px", "rowGap": "8px", "letterSpacing": "normal"}}
  ],
  "alignments": [
    {"selectors": [".title", ".amount"], "edge": "left", "tolerance": 0.5}
  ]
}
```

- 360·768·1440px 폭에서 viewport-폭.png와 results.json을 저장한다. 매번 별도 출력 폴더를 지정한다. 이 검사는 데스크톱 브라우저의 창 폭을 바꾼다. 터치 기기와 실제 모바일 브라우저는 별도로 확인한다.
- 승인된 캡처가 있으면 --baseline ./artifacts/approved를 추가한다. 같은 브라우저와 OS에서 PNG 바이트를 비교한다. 시간, 애니메이션, 글꼴, 비동기 요청에 따라 차이가 생길 수 있다. 동적 화면은 기존 프로젝트 테스트에서 준비 상태와 데이터를 고정한다.
- 종료 코드 0은 지정한 검사 통과, 1은 불일치, 2는 실행 오류다. 검사에 통과해도 캡처를 열어 의도한 화면이 표시됐는지 확인한다.
