# with-codex

[English](README.md) · [설치 안내](../../README.ko.md)

Claude Code가 먼저 요청을 처리하고 Codex가 같은 범위를 확인합니다. Claude Code에서 Codex 플러그인의 `/codex:rescue`와 `/codex:review`를 사용할 수 있어야 합니다. 필요하면 `/codex:setup`으로 인증하세요.

- `/with-codex:with-codex 이 마이그레이션에서 서비스가 중단될 수 있는지 확인해 줘` — 진행이 막히면 Codex에 조사를 맡기고, 작업을 마치면 검토를 요청합니다. 두 결과가 다르면 근거를 비교합니다.
- `/with-codex:with-codex --review-only 마지막 변경을 검토해 줘` — 검토만 요청합니다.
- `/with-codex:with-codex --rescue-only 이 오류의 원인을 찾아 줘` — 원인 조사만 요청합니다.

[명령 지침](commands/with-codex.md)은 Claude Code용입니다.
