# File Renamer & Audit Log

A simple, efficient Python tool to clean up messy filenames and maintain a permanent history of all changes.

## Features
- Automatically converts filenames to lowercase.
- Replaces spaces with underscores for GitHub compatibility.
- Creates a `renamer_log.txt` audit trail for every rename.
- Built-in safety switch (`apply = False`) for testing.

## How to use
1. Place your files in `Test_folder`.
2. Set `apply = True` in `main.py` when ready.
3. Run `python main.py`.