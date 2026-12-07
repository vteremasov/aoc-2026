import argparse
import importlib


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--day", type=int, required=True)
    parser.add_argument("--step", type=int, required=True)
    parser.add_argument("--input", type=str, required=True)
    args = parser.parse_args()

    print(f"Solving day: {args.day} - step: {args.step}")

    solution = importlib.import_module(f"day-{args.day}.step{args.step}")

    with open(args.input) as f:
        print(f"Solution: {solution.solve(f.read().strip())}")


if __name__ == "__main__":
    print("here")
    main()
