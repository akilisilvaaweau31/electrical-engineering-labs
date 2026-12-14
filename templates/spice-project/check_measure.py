"""Compare one scalar ngspice .meas FIND result against an absolute tolerance."""

import argparse
import sys
from contextlib import nullcontext
from decimal import Decimal, DecimalException, Inexact, localcontext


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", help="UTF-8 log file or - for standard input")
    parser.add_argument("name")
    parser.add_argument("expected")
    parser.add_argument("tolerance")
    args = parser.parse_args()
    if not args.name.strip():
        parser.error("measurement name is required")

    matches = []
    try:
        source = nullcontext(sys.stdin) if args.log == "-" else open(args.log, encoding="utf-8")
        with source as log:
            for line in log:
                key, sep, value = line.partition("=")
                if sep and key.strip().lower() == args.name.lower():
                    matches.append(value.strip())
    except (OSError, UnicodeError) as exc:
        parser.error(f"cannot read log: {exc}")
    if len(matches) != 1:
        parser.error(f"expected one {args.name} result, found {len(matches)}")

    fields = matches[0], args.expected, args.tolerance
    if any("_" in field for field in fields):
        parser.error("unexpected separator in decimal input")
    try:
        observed, expected, tolerance = map(Decimal, fields)
        if not all(value.is_finite() for value in (observed, expected, tolerance)):
            parser.error("measurement, prediction and tolerance must be finite")
        if tolerance < 0:
            parser.error("tolerance must be nonnegative")

        # Cover all decimal places plus a carry, including scientific notation.
        # Bound extreme spans and reject any rounding that could hide a failure.
        with localcontext() as context:
            high = max(observed.adjusted(), expected.adjusted())
            low = min(observed.as_tuple().exponent, expected.as_tuple().exponent)
            context.prec = min(context.Emax, high - low + 2)
            context.traps[Inexact] = True
            error = abs(observed - expected)
    except DecimalException as exc:
        parser.error(f"invalid decimal or inexact comparison: {exc}")

    passed = error <= tolerance
    print(f"{'PASS' if passed else 'FAIL'} {args.name} observed={observed} "
          f"expected={expected} abs_error={error} tolerance={tolerance}")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
