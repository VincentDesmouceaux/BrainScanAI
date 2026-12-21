import ast
import json
import subprocess
from pathlib import Path

for name in subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0"):
    if not name or any(p in {".venv", "venv", "node_modules"} for p in Path(name).parts):
        continue
    path = Path(name)
    if path.suffix == ".py":
        ast.parse(path.read_bytes(), filename=name)
    elif path.suffix == ".ipynb":
        notebook = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(notebook.get("cells"), list) or not isinstance(notebook.get("nbformat"), int):
            raise ValueError(f"Invalid notebook: {name}")
print("Tracked Python syntax and notebook structure checked (not execution).")
