---
name: mesh-scale-check
description: Diagnose unexpected dimensions after exporting or importing a 3D model. Use when two tools disagree on physical size, units or axis order.
---

# Did the part actually shrink?

Work in the language of the request. Use measurements or a disposable copy. Keep the source file untouched. If a viewer only shows a bare number, ask which unit it displays before suggesting a correction.

## Measure the same thing twice

1. Pick two or three identifiable, nonparallel edges. Record their endpoints, values and displayed units before export and after import. A pair of points measured in world space should be compared with the same pair in world space.
2. Separate local mesh dimensions from evaluated scene dimensions. A parent transform can affect one object even when its own scale reads 1. Record any transforms baked into the export.
3. A rotation can change an axis-aligned bounding box. If width and height seem swapped, compare named edges before scaling anything. Never sort dimensions to make them match.
4. Identify where the first mismatch appears. Measure the design, the exported file in an independent reader, and the final import when possible. Mark any missing stage as unknown.

## Compare distances

Convert both sides to millimetres. Multiply metres by 1000, centimetres by 10 and inches by 25.4. For each matching edge compute the imported length divided by the original length. A missing or collapsed edge needs a separate geometry check.

The optional Python 3.9+ helper compares numbers offline. Run it from this directory. The default relative tolerance is 0.1%. Adjust it for the precision of the measurements and report what you used.

~~~sh
python3 compare_lengths.py --before 100 20 --from-unit mm --after 0.1 0.02 --to-unit m
~~~

- If all ratios are close to 1, check display units and framing first. The sampled distances agree.
- If you have only one mismatch and no second measurement, request another independent length before inferring uniform scale.
- If multiple ratios agree away from 1, check the importer, export conversion and inherited scale. Compare the same file in another local viewer. If only one reader differs, inspect that reader first.
- If the ratios disagree, check landmark pairing and transforms. A single global multiplier may distort a correct edge.

## Report the next test

Show before and after lengths in mm, ratios, likely cause, uncertainty and one reversible check. Only suggest a reciprocal correction when the direction of conversion is verified. For a confirmed ratio of 0.001 the inverse is 1000. Applying it at both export and import would correct twice.

## Sanity checks

- 100 and 20 mm to 0.1 and 0.02 m gives ratios 1 and 1. Leave the geometry alone.
- 100 and 20 mm to 0.1 and 0.02 mm gives 0.001 on both. Check unit conversion.
- 100 and 20 mm to 20 and 100 mm gives 0.2 and 5. Confirm matching edges.
