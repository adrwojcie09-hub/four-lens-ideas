---
name: vision-loop
description: Verify a requested native desktop action using before and after views. Use when a click has an uncertain result, several windows look alike, or a duplicate action would be costly.
---

# Vision Loop

A button press proves an attempt. Define the visible evidence that would prove the requested result before interacting. Work in the user's language and use only available, authorized controls.

## Observe

- Use the narrowest view that shows the app, account or document, target and current state. Prefer the app's accessibility view for labels and a cropped screenshot for visual ambiguity.
- If the requested state is already present, report it and stop. If two accounts or windows are plausible, resolve the destination first.
- Check for an existing draft before typing. Preserve unrelated work. If the destination, focus or selected object changes, take another look before acting.

## Act and verify

Use a labeled control or menu item over a guessed position. Perform one state-changing step, then inspect the result. Reacquire controls whenever the view changes. Before submitting anything, check the exact content and destination against the user's authorization.

For an uncertain result, distinguish three cases:

1. **Confirmed.** An identifying row, status or saved value shows the intended change. Stop.
2. **Pending.** A progress indicator or ambiguous screen is visible. Check the destination for an existing result before trying again. Never repeat an uncertain submission.
3. **Blocked.** A clear error is visible. Record the message and try a different reversible route if appropriate. Stop after three distinct unsuccessful attempts or earlier if access or user action is required.

Report what changed, what proves it, and any remaining uncertainty. Keep unrelated information out of screenshots and reports.

## Example

A user wants one calendar event at 19:00. The import dialog disappears. Search for the title and inspect the date, time and target calendar. One correct result confirms success. Two results need a duplicate check. Zero results while sync is pending is a reason to wait and recheck before importing again.
