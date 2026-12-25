#!/usr/bin/env python3
"""Set enabled=0 on every dnf repo except the managed vorb-base.repo."""

import configparser
import sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else "/etc/yum.repos.d")
changed = []
for path in sorted(root.glob("*.repo")):
    if path.name == "vorb-base.repo":
        continue
    parser = configparser.ConfigParser(interpolation=None)
    try:
        parser.read(path)
    except configparser.Error as exc:
        print(f"{path.name}: {exc}", file=sys.stderr)
        sys.exit(1)
    dirty = False
    for section in parser.sections():
        if parser.get(section, "enabled", fallback="1") == "0":
            continue
        parser.set(section, "enabled", "0")
        dirty = True
    if not dirty:
        continue
    with path.open("w") as handle:
        parser.write(handle)
    changed.append(path.name)
if changed:
    print("disabled " + " ".join(changed))
else:
    print("unchanged")
