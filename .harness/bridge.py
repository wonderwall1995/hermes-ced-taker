"""Thin, portable adapter. Contains no development rules or credentials."""

import os
from pathlib import Path
import runpy
import sys


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    project = Path(__file__).resolve().parent.parent
    override = os.environ.get("PRIVATE_HARNESS_ROOT")
    candidates = [Path(override).expanduser().resolve()] if override else [project, *project.parents]
    for root in candidates:
        if (root / ".harness/root.json").is_file() and (root / "scripts/harness.py").is_file():
            if "--req-help" in sys.argv:
                print((root / "docs/workflows/req.md").read_text(encoding="utf-8"))
                return 0
            if len(sys.argv) > 1 and sys.argv[1] == "--req":
                sys.path.insert(0, str(root / "scripts"))
                tasks = runpy.run_path(str(root / "scripts/tasks.py"))
                return tasks["main"](sys.argv[2:], root, str(project))
            module = runpy.run_path(str(root / "scripts/harness.py"))
            return module["hook_main"](root, project)
    print("private-harness: common rules NOT loaded. Place this checkout under the harness "
          "or set PRIVATE_HARNESS_ROOT to your reviewed harness checkout.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
