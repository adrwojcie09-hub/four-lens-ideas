# Example: Did my 3D part actually shrink?

**Input.** A reference edge is 100 mm in the design tool. After export and import the viewer reports 0.1. A second export produced the same result. Keep the original file untouched.

**Start with the unit label.** It takes a few seconds and can rule out a geometry change before you touch the model.

### 1. Check what the viewer measures

- **Idea** — The viewer may be displaying metres.
- **Evidence** — 100 mm divided by 1,000 is 0.1 m. The viewer's unit is still unknown.
- **Catch** — A bare number cannot tell you the unit or which edge was selected.
- **Test** — Measure the same two endpoints and read the unit. If the result is 0.1 m, the length is correct. If it is 0.1 mm, continue.

### 2. Compare two independent readers

- **Idea** — Use a second viewer as a cross-check.
- **Evidence** — Repeating the same export only tested one workflow. An importer issue is still a hypothesis.
- **Catch** — Two viewers may share the same import library or default unit.
- **Test** — Open the same file locally in another reader. Record the length and unit in each. If only one gives the wrong length after conversion to mm, check that reader's import settings first.

### 3. Send a reference shape through the same workflow

- **Idea** — A new shape with unequal sides makes it easier to spot a swapped axis or a uniform scale change.
- **Evidence** — A 10 × 20 × 30 mm box scaled uniformly by 0.001 would measure 0.01 × 0.02 × 0.03 mm.
- **Catch** — A clean box can miss transforms inherited from a parent object in the original scene.
- **Test** — Export the box separately with the same settings. Compare all three lengths in mm. If the box is correct, inspect the original object's transforms and parent hierarchy.

**Tempting shortcut:** multiplying the original by 1,000 before checking units could make a correctly sized part a thousand times too large.
