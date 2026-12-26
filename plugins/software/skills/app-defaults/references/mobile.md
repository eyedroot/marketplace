# Mobile

## Navigation and interruptions

- Make search and Settings reachable by touch. Offer a visible action menu alongside long press or swipe. Use a destination picker for moves. Preserve selection when switching between a tablet split view and a phone stack.
- Respect safe areas, the keyboard, text scaling and screen readers. Keep the focused field and primary action reachable. Check iOS back gestures and Android system Back with a keyboard, modal and nested route. Protect unsaved work when leaving.
- In Settings → Appearance, offer Light, Dark and System. Check navigation, sheets, status bar icons and the launch-to-app transition. Change the OS theme while backgrounded and resume. System must follow it, while an explicit choice stays fixed.
- Restore preferences and any session before routing to private content. Keep the language preference separate from the resolved device locale. Re-evaluate System on return to the foreground without overriding a manual choice. Include native permission copy in localization checks.
- Save drafts before suspension when possible. Exercise backgrounding, process death and a cold start. On reconnect, retry safe reads and reconcile pending writes before resending. Keep local state scoped to the account and clear private views on sign-out.

## Optional capabilities

For notifications or deep links, validate the destination and access before navigation. Handle the initial response and live events through one route. Deduplicate repeated delivery, wait for authentication, refresh affected data and fall back safely for deleted targets. Remove listeners on teardown.

Request permissions in context. Explain the benefit, support denial and revoked access, and provide a route to system settings when appropriate. Use local fixtures for permission and notification tests. For purchases, test cancellation, entitlement refresh and restore in a sandbox. Never use real charges.

## Updates

Inspect the installed build's platform, channel, runtime version and startup policy. For Expo, check app configuration, build profiles and the update provider together. Follow [Expo runtime compatibility](https://docs.expo.dev/eas-update/runtime-versions/). Deliver only compatible JavaScript and assets over the air (OTA). Native module, entitlement or other native runtime changes require a new binary through the appropriate store or distribution channel.

- Check when enabled at launch and on a throttled foreground transition. Allow one check at a time. Avoid duplicate downloads and prompts while an update is pending. Keep offline startup usable.
- With a compatible update ready, explain what will change and offer Restart now or Later. Retain drafts and defer during payment, sign-in or active editing. A dismissal must not trigger a reload. Account for automatic application on the next launch and explain it accurately. If explicit consent is required before any activation, configure startup and fetch timing accordingly.
- For a store release, offer to open the correct listing and allow deferral. Do not simulate installation or force a reload. Recover from failed checks or reloads without a restart loop.

## Verification

Use isolated iOS and Android builds where available. Test a first launch, manual language change, device locale change, large text, keyboard overlap, permission denial, offline resume and a duplicate notification on cold and warm starts. Confirm one navigation and one write. For updates, use a release-like build, exercise Later and acceptance, and verify the active update identifier and restored work after restart. Check that an incompatible runtime stays on its existing bundle. Report each platform and delivery path separately.
