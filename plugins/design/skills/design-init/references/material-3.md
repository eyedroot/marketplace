# Material 3

- [창 크기 분류](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes)에 따라 현재 앱 창을 기준으로 판단한다. Android에서 600dp와 840dp 전후로 목록과 상세 화면이 함께 들어가는지 확인한다. 웹 분기점은 별도로 정한다.
- [Material 3 테마](https://developer.android.com/develop/ui/compose/designsystems/material3)에서 배경과 그 위의 콘텐츠 색상을 짝으로 사용한다. 색상, 서체, 모양을 테마에서 가져온다.
- 창 크기가 바뀌어도 선택한 항목과 입력값을 유지한다. 분할 화면과 큰 글씨에서 탐색 영역이 본문을 가리지 않는지 확인한다.
