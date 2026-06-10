#!/usr/bin/env python3
"""A simple greeting module to test GitHub workflow."""


def greet(name: str = "World") -> str:
    """Return a greeting message."""
    return f"Hello, {name}!"


def main() -> None:
    """Main entry point."""
    print(greet())
    print(greet("GitHub"))
    print(greet("gaox996"))


if __name__ == "__main__":
    main()
