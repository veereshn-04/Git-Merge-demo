# Git Merge Demo (Cafe Menu)

A tiny practice repository for demonstrating branches, merges and merge conflicts.

## Files

| File | Purpose |
| --- | --- |
| `menu.txt` | The cafe menu that the demo edits |
| `show_menu.py` | Prints the menu. Refuses to run if conflict markers are left in `menu.txt` |
| `.gitattributes` | Makes line endings consistent between Windows and Linux machines |
| `.gitignore` | Keeps Python and editor files out of the repository |

## Try it

```
python show_menu.py
```

On Windows you can also use `py show_menu.py`.

## Rules for the demo

- Never commit directly to `main`. Work on your own branch named `feature/<topic>`.
- Keep each edit to a single line of `menu.txt`.
- Run `python show_menu.py` after every merge to check the result.
