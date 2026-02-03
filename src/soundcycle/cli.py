"""Simple CLI utilities for soundcycle."""

import argparse


def greet(name: str = "world") -> str:
    """Return a greeting for `name`."""
    return f"Hello, {name}!"


def main() -> None:
    parser = argparse.ArgumentParser(description="soundcycle utilities")
    parser.add_argument("--name", default="world", help="name to greet")
    args = parser.parse_args()
    print(greet(args.name))


if __name__ == "__main__":
    main()
