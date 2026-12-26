---
name: design-init
description: 새 제품의 UI 디자인 기준을 정하거나 기존 프로젝트의 DESIGN.md와 디자인 토큰을 처음 만들고 정비할 때 사용한다. Initialize product design guidelines, themes and tokens. 개별 화면 수정은 design-system에 맡긴다.
---

# 제품별 디자인 기준

1. 작업 범위와 제품 루트를 확인한다. 대상 사용자와 주요 작업, 플랫폼, 입력 방식, 정보 밀도, 지원 언어를 파악한다. 기존 DESIGN.md, 테마, 공통 컴포넌트, 대표 화면을 먼저 읽는다. 모노레포에서 다른 앱의 규칙을 덮어쓰지 않는다.
2. 기존 브랜드와 플랫폼 관례를 우선한다. 아래에서 필요한 자료만 읽고 주 기준과 선택 이유를 기록한다. 여러 체계의 수치가 다르면 제품에서 사용할 값 하나를 정한다.
   - Apple 앱과 네이티브 컨트롤은 [HIG](references/apple-hig.md)
   - Android와 가변 창은 [Material 3](references/material-3.md)
   - 업무용 웹과 데스크톱 도구는 [Fluent 2](references/fluent-2.md)
   - 표와 데이터 중심 화면은 [Carbon](references/carbon.md)
3. [제품 문서 양식](assets/DESIGN.md)을 바탕으로 제품 루트에 DESIGN.md를 작성한다. 기존 문서가 있으면 필요한 부분만 보완한다. 예시를 제품의 실제 결정으로 교체하고 미정 사항은 구분한다. 문서만 요청받았으면 여기서 마친다.
4. 구현 범위에 포함된 경우 기존 테마나 CSS 변수, 네이티브 스타일에 토큰을 정의하고 대표 컴포넌트가 이를 참조하게 한다. 값의 원본은 한 곳에 둔다. 문서에는 코드 경로와 사용 기준을 적는다. 스택이 미정이면 새 프레임워크를 설치하지 않는다.
5. 실행 가능한 UI가 있으면 design-review로 대표 화면을 검증한다. 초기 기준 이미지 채택 여부는 사용자에게 맡긴다. 적용한 파일과 검증하지 못한 환경을 구분해 알린다.
