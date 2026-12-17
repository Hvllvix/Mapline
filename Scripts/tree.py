import sys
from pathlib import Path

Ignore = {".git", "__pycache__", ".ipynb_checkpoints", "node_modules", ".venv", "venv"}


def Tree(Root: Path, Lines, Prefix: str = ""):
    Entries = sorted((Entry for Entry in Root.iterdir() if Entry.name not in Ignore), key = lambda Entry : (Entry.is_file(), Entry.name.lower()))
    for Index, Entry in enumerate(Entries):
        Last = Index == len(Entries) - 1
        Lines.append(f"{Prefix}{'└── ' if Last else '├── '}{Entry.name}")
        if Entry.is_dir():
            Tree(Entry, Lines, Prefix + ("    " if Last else "│   "))


if __name__ == "__main__":
    Root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    Lines = [Root.name + "/"]
    Tree(Root, Lines)
    Path("tree.txt").write_text("\n".join(Lines) + "\n", encoding = "utf-8")