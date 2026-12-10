"""Run one day's Python solution on a personal input or an example file."""
import argparse
from importlib import import_module
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("day", type=int, choices=range(1, 11))
    parser.add_argument("input", nargs="?", type=Path)
    parser.add_argument("--part", type=int, choices=(1, 2), help="run only this part")
    args = parser.parse_args()
    name = f"day{args.day:02}"
    path = args.input or Path(__file__).parent / "inputs" / f"{name}.txt"
    data = path.read_text()
    module = import_module(name)
    for number in ([args.part] if args.part else (1, 2)):
        solve = getattr(module, f"part{number}")
        print(f"Part {number}: {solve(data)}")


if __name__ == "__main__":
    main()
