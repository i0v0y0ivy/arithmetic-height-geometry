"""Run every worked example or select IDs, e.g. python run_all.py 03 05."""
import argparse
import json
from ahg.examples import example


def encode(obj):
    if getattr(obj, "is_Integer", False):
        return int(obj)
    return str(obj)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("numbers", nargs="*", type=int, metavar="ID")
    args = parser.parse_args()
    if any(n not in range(1,11) for n in args.numbers):
        parser.error("IDs are integers from 1 through 10")
    data = {f"AHG-{i:02d}":example(i) for i in args.numbers or range(1,11)}
    print(json.dumps(data, default=encode,ensure_ascii=False, indent=2))
