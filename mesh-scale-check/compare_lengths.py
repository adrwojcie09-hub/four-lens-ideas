"""Compare matching distances before and after a 3D round trip. Python 3.9+."""

import argparse
import math

TO_MM = {"mm": 1.0, "cm": 10.0, "m": 1000.0, "in": 25.4}


def compare(source, target, source_unit, target_unit, tolerance=0.001):
    """Return a diagnosis and the dimensionless target/source ratios."""
    if len(source) != len(target) or not source:
        raise ValueError("Provide the same nonzero number of distances on each side.")
    if not math.isfinite(tolerance) or not 0 <= tolerance < 1:
        raise ValueError("Use a relative tolerance in [0, 1).")

    ratios = []
    for before, after in zip(source, target):
        a = before * TO_MM[source_unit]
        b = after * TO_MM[target_unit]
        if not (math.isfinite(a) and math.isfinite(b) and a > 0 and b > 0):
            raise ValueError("Use finite, positive lengths in the stated units.")
        ratio = b / a
        if not math.isfinite(ratio) or ratio == 0:
            raise ValueError("Ratio outside the supported numeric range.")
        ratios.append(ratio)

    if all(abs(r - 1) <= tolerance for r in ratios):
        return "Measured lengths agree", ratios
    if len(ratios) == 1:
        return "One mismatch; measure a second independent length", ratios
    if max(ratios) - min(ratios) <= tolerance * max(ratios):
        return "Consistent scale difference across sampled distances", ratios
    return "Ratios differ; check landmark pairing and transforms", ratios


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--before", type=float, nargs="+", required=True)
    parser.add_argument("--after", type=float, nargs="+", required=True)
    parser.add_argument("--from-unit", choices=TO_MM, required=True)
    parser.add_argument("--to-unit", choices=TO_MM, required=True)
    parser.add_argument("--tolerance", type=float, default=0.001,
                        help="Relative tolerance, default 0.001 (0.1 percent)")
    args = parser.parse_args()
    try:
        result, ratios = compare(args.before, args.after, args.from_unit,
                                 args.to_unit, args.tolerance)
    except ValueError as exc:
        parser.error(str(exc))
    print(result)
    print("After / before:", ", ".join(f"{r:.9g}" for r in ratios))


if __name__ == "__main__":
    main()
