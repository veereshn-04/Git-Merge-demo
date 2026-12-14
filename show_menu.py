"""Print the cafe menu.

Run:  python show_menu.py      (on Windows you can also use: py show_menu.py)

It refuses to run if menu.txt still contains merge conflict markers, so you
can use it to check that a conflict was resolved properly.
"""
from pathlib import Path

def has_conflict_markers(text):
    for line in text.splitlines():
        if line == "=======" or line.startswith(("<<<<<<< ", ">>>>>>> ")):
            return True
    return False


def main():
    menu = Path(__file__).with_name("menu.txt")
    text = menu.read_text(encoding="utf-8")
    if has_conflict_markers(text):
        raise SystemExit("menu.txt still has conflict markers. Resolve them first.")
    print(text)


if __name__ == "__main__":
    main()
