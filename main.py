from cmath import log
from pathlib import Path

folder=Path("Test_folder")
apply = True  # Set to False to only preview changes without renaming files

for f in folder.iterdir():
    if f.is_file():
        new_name = f.stem.lower().replace(" ", "_") + f.suffix
        print(f"{f.name} -> {new_name}")
        if apply:
            f.rename(folder / new_name)
            with open("rename_log.txt", "a") as log:
                log.write(f"{f.name} -> {new_name}\n")