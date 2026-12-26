# Desktop

## Commands and windows

Use the app's command registry or native actions so shortcuts, menus, context menus and buttons share the same target, availability and undo operation. Route to the focused window. Leave text editing, shortcuts owned by the OS and active input composition intact.

| Entry point | Expected behavior | Exercise |
| --- | --- | --- |
| Cmd+P on macOS, Ctrl+P elsewhere | Open Quick Open in file or workspace apps. Focus the search field, match names and paths, and show parent paths for duplicates. | Type a partial path, use arrows and Enter, then reopen and press Escape to restore focus. Check empty results and a file removed during search. |
| Cmd+, on macOS, Ctrl+, where appropriate elsewhere | Open Settings from the app menu or shortcut. Reuse the existing settings window and focus it. | Invoke twice, change language, restart and verify persistence. |
| Settings → Appearance | Apply Light, Dark or System to all app windows and panels. | With two windows open, switch modes, change the OS theme and open a new window. Verify all three windows and a context menu. |
| View menu and Settings | Show, hide, resize and move the navigation sidebar between left and right. Keep the selection, scroll position and editor focus. | Drag the inner edge on both sides, shrink the window, reopen it and verify side, width and visibility. Keep a way to restore a hidden pane. |

Quick Open is a product preference. Check Print and user remaps before binding P. In a new file app keep Print reachable from the menu when supported. Preserve an existing binding conflict, expose both commands and describe the available remap. Keep search cancellable and ignore stale results.

## Files and selection

- Right-click an unselected row to target it. Right-click within a selection to retain the group. On empty space offer creation and paste when valid. On items offer applicable actions such as Open, Rename, Duplicate, Copy Path, Reveal in Finder or file manager, Move To and Move to Trash. Use the native text menu in editors. Provide keyboard access and disable invalid or read-only operations.
- Let users drag selected files to folders. Preview the destination and move or copy effect, support scrolling and cancellation, and offer the same operation through Move To. Distinguish internal moves from external imports. Default external imports to copy and keep the originals.
- Validate again at drop time using the storage layer. Reject self and descendant drops, out-of-scope paths and inaccessible targets. Handle same-folder drops as no-ops. Resolve collisions explicitly, including case and Unicode variants. Never silently replace a file.
- Preserve unsaved edits. Update open tabs, recent paths, selection and indexes only for successful operations. Group undo where safe, report partial failures by item and avoid irreversible deletion by default.
- Test two selected files, a collision, a forbidden folder, Escape and undo. Compare file contents on disk after reopening. Verify the menu and drag routes give the same result.

## Remote updates

When the channel or feed is undecided, test the update flow with local fixtures, identify missing release configuration and keep the live integration disabled. Do not provision a service or invent a production endpoint.

For direct downloads, provide automatic checks and a manual Check for Updates action. Use the existing trusted feed and signed updater. Verify the target platform, architecture, channel and newer version. Show current and proposed versions, release notes, Update and Later. Remember deferral without repeated prompts and keep manual retry available.

After consent, save or defer if work is dirty, show progress, verify the package before installation and restart safely. Keep the previous installation usable after a failed download or verification. For store builds, route to the store and respect its update controls.

Use the project's actual stack. For Swift inspect menu commands, window state and the configured updater such as [Sparkle](https://sparkle-project.org/documentation/). For [Tauri 2](https://v2.tauri.app/plugin/updater/) check native permissions and the Rust side of file and update operations. For Rust with Rune inspect the host's event loop, command bindings and packaging before choosing integrations. Keep private signing material outside the client.

With isolated builds and a test feed, exercise no update, Later, offline retry, rejected package and an actual older-to-newer upgrade. Confirm the running version, saved content and preferences after restart. If a signed test build is unavailable, report that gap.
