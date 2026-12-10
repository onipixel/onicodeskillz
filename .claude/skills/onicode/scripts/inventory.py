"""List first-party documentation evidence candidates by category."""
import os
from pathlib import Path
import subprocess
import sys

SKIP = {".git", "node_modules", ".venv", "__pycache__", "dist", "build", "vendor", "target", ".next"}

def files(root):
    try:
        result = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-co", "--exclude-standard", "-z"],
            check=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        )
        for raw in result.stdout.split(b"\0"):
            if raw:
                yield Path(os.fsdecode(raw))
    except (FileNotFoundError, subprocess.CalledProcessError):
        for folder, dirs, names in os.walk(root):
            dirs[:] = sorted(d for d in dirs if d not in SKIP)
            for name in names:
                yield (Path(folder) / name).relative_to(root)

def category(path):
    name = path.name.lower()
    if name.startswith(("readme", "roadmap", "design", "spec.", "contributing")) or name.endswith(".md"):
        return "Documentation"
    if name in {"go.mod", "cargo.toml", "package.json", "pyproject.toml", "pom.xml", "gemfile", "composer.json", "makefile"} or name.endswith((".sln", ".csproj")):
        return "Build and workspace"
    if ".github" in path.parts or name.startswith(("dockerfile", "compose.", ".gitlab-ci")):
        return "Automation"
    if "test" in name or any(p.lower() in {"tests", "spec", "test"} for p in path.parts):
        return "Tests"
    if name.split(".")[0] in {"main", "app", "index", "program", "server", "cli", "__main__"}:
        return "Entry candidates"
    return "Other source and assets"

def main():
    root = Path(sys.argv[1]).resolve()
    if not root.is_dir():
        sys.exit("Expected a repository directory")
    groups = {}
    for path in sorted(set(files(root))):
        if SKIP.intersection(path.parts) or path.name.startswith(".env") or path.parts[:2] == (".claude", "skills"):
            continue
        if (root / path).is_file():
            groups.setdefault(category(path), []).append(path)
    for group, paths in sorted(groups.items()):
        print(f"\n{group} ({len(paths)} files, up to 50 shown)")
        for path in paths[:50]:
            print(path.as_posix())

if __name__ == "__main__":
    main()
