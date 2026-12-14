import os
import re
import subprocess
import tomllib
from pathlib import Path

version = tomllib.loads(Path("pyproject.toml").read_text("utf-8"))["project"]["version"]
tag = f"inpsPyPI-v{version}"

init = Path("inpsPyPI/__init__.py").read_text("utf-8")
m = re.search(r"# changes:\s*\n((?:\s*#\s*-.*\n?)+)", init, re.IGNORECASE)
changes = (
    "\n".join(line.strip().lstrip("#").strip() for line in m.group(1).strip().splitlines())
    if m
    else "- No changes specified."
)

out = subprocess.run(
    ["git", "ls-remote", "--tags", "origin", f"refs/tags/{tag}"],
    capture_output=True, text=True, check=True,
).stdout
exists = bool(out.strip())

Path("RELEASE_NOTES.md").write_text(
    f"Auto-generated release.\n\nVersion: v{version}\n\nChanges:\n{changes}\n", "utf-8"
)
with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
    f.write(f"version={version}\ntag={tag}\nexists={str(exists).lower()}\n")
