"""A small command-line greeting application."""

import sys


def greet(name):
    """Return a friendly greeting for *name*."""
    return f"Hello, {name}!"


def main():
    """Print a greeting for the supplied name, or World by default."""
    name = sys.argv[1] if len(sys.argv) > 1 else "World"
    print(greet(name))


if __name__ == "__main__":
    main()
