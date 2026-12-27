# Link sprites

Community-made player sprites for A Link to the Past, for use in [z3-map-rando](https://github.com/blkerby/z3-map-rando).

- `sprites/<id>.zspr`: The sprites, in ZSPR format.
- `sprites.json`: Each sprite's name, author, upstream version, tags, and any usage note, by ID.

The sprites belong to their respective authors, credited in `sprites.json`.

IDs are saved in players' settings, so avoid renaming an ID or reusing it for another sprite.

## Importing

The sprites come from the approved list at http://smalttpr.mymm1.com/sprites/. To import new and updated sprites, run:

```sh
scripts/import_sprites.py
```

Sprites that are no longer listed are reported but kept.
