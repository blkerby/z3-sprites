#!/usr/bin/env python3
"""Import the approved A Link to the Past sprites from the SMALttPR sprite list.

Downloads new and updated sprites into sprites/ and rewrites sprites.json. Sprites that are
no longer listed are reported but kept.
"""

import json
import re
import struct
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPRITES = ROOT / "sprites"
METADATA = ROOT / "sprites.json"
LIST_URL = "http://smalttpr.mymm1.com/sprites/"
# The vanilla sprite, which comes from the player's ROM.
EXCLUDED = {"001"}


def main():
    with urllib.request.urlopen(LIST_URL, timeout=30) as response:
        listed = json.load(response)["z3"]["approved"]
    old = json.loads(METADATA.read_text()) if METADATA.exists() else {}
    new = dict(old)
    SPRITES.mkdir(exist_ok=True)
    for sprite_id, sprite in listed.items():
        if sprite_id in EXCLUDED:
            continue
        # IDs become file names.
        if not re.fullmatch(r"[a-z0-9_-]+", sprite_id):
            raise SystemExit(f"Unsupported sprite ID: {sprite_id!r}")
        entry = {"name": sprite["name"], "author": sprite["author"], "version": sprite.get("version")}
        # A few tags are listed both with and without an initial capital.
        entry["tags"] = [tag[0].upper() + tag[1:] for tag in sprite.get("tags", [])]
        if "note" in sprite:
            entry["note"] = " ".join(sprite["note"])
        path = SPRITES / f"{sprite_id}.zspr"
        if not path.exists() or old.get(sprite_id, {}).get("version") != entry["version"]:
            try:
                with urllib.request.urlopen(sprite["file"], timeout=30) as response:
                    data = response.read()
            except OSError as error:
                print(f"Failed: {sprite_id}: {error}")
                continue
            layout = struct.unpack_from("<4sB8xH4xHH", data)
            if layout != (b"ZSPR", 1, 0x7000, 0x7C, 1):
                print(f"Failed: {sprite_id}: unexpected file layout")
                continue
            path.write_bytes(data)
            print(f"{'Updated' if sprite_id in old else 'Added'}: {sprite_id}")
        new[sprite_id] = entry

    for sprite_id in sorted(old.keys() - listed.keys()):
        print(f"No longer listed: {sprite_id}")
    METADATA.write_text(json.dumps(dict(sorted(new.items())), indent=2, ensure_ascii=False) + "\n")
    print(f"{len(new)} sprites")


if __name__ == "__main__":
    main()
