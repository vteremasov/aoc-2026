import argparse
from datetime import date
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--day", default="today")
    args = parser.parse_args()
    d = args.day
    if args.day == "today":
        d = date.today().day

    path = Path(f"day-{d}")
    path.mkdir(parents=True, exist_ok=True)
    (path / "__init__.py").write_text("\n", encoding="utf-8")

    (path / "step1.py").write_text("""
def solve(input: str) -> int:
    print("implement me")
    return 0

""", encoding="utf-8")

    (path / "step2.py").write_text("""
def solve(input: str) -> int:
    print("implement me")
    return 0

""", encoding="utf-8")

if __name__ == "__main__":
    main()
