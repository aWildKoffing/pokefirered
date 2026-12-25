# npc_characters

Tools for characters on the map and in battle: rivals, story characters, new trainers. [docs/adding_overworld_sprites.md](../../docs/adding_overworld_sprites.md) explains the images and the code; the `npc-characters` skill has the workflow. For the character that the player controls, see [tools/player_characters](../player_characters), whose drawing functions this tool uses.

They need Python 3 and Pillow (`python3 -m pip install Pillow`). Run them from the root of the repo.

## npc_characters.py: art and code

| Command | What it does |
|---|---|
| `gallery map\|portrait [NAME\|FILE.png ...]` | Draws map sprites or portraits side by side, all of them if no name is given. Takes files too, so drafts can be put beside finished art. `--scale N`, `--grid` for coordinates, `--out FILE` (default `playtests/npc_characters/gallery.png`, ignored by Git) |
| `look map\|portrait NAME` | Prints pixels as palette positions. `--box LEFT,TOP,RIGHT,BOTTOM` for a part, `--frames 3,5,7` for other frames |
| `add NAME [--map --text male\|female] [--portrait]` | Adds finished art to the game code: 7 files for a map sprite, 5 for a portrait. `--own-palette` if the map sprite uses none of the four shared palettes: it also writes `NAME.pal` and `NAME_reflection.pal`, and changes `src/event_object_movement.c`. **It changes source files**, but only if the art passes `check` and every place was found |
| `check NAME ... [--rom]` | Looks for wrong sizes, colors and palette order, and for missing entries in the code. `--rom` compares the art with the built ROM |
| `frames NAME SCREENSHOT.png ...` | Says which walking frames can be seen, pixel for pixel, in screenshots |

The art goes in `graphics/object_events/pics/people/NAME.png`, and `graphics/trainers/front_pics/NAME_front_pic.png` with `graphics/trainers/palettes/NAME.pal`.

`add` does not make trainers, teams, trainer classes, map placement or scripts. It has no undo: use Git.

For drawing, a script can import `portrait`, `take`, `save_portrait` and `save_map_sprite` from it, and `art`, `paste`, `blank` and `read_frames` from the player tool through it. The skill has an example.

## teams.py: battles

| Command | What it does |
|---|---|
| `trainers MAP ...` | The teams on a map, to choose fitting levels |
| `learn SPECIES LEVEL` | Types, stats, who already uses it, and its moves with type, power and physical or special |
| `check SPECIES:LEVEL:MOVE,MOVE,... ...` | Impossible moves or evolutions, types the team cannot hit hard, and who can take each weakness |
| `suggest LEVEL` | Balanced teams. `--with` and `--not` species, `--size N`, `--unused-below LEVEL` for species that no trainer uses before that level |

```bash
python3 tools/npc_characters/teams.py check NIDOKING:42:EARTHQUAKE,SLUDGE_BOMB LAPRAS:42:SURF,ICE_BEAM
```

Everything is read from the source, so it follows changes to species, moves, evolutions and the type chart. Limits:

- Moves whose power depends on something, such as Magnitude and Return, do not count as coverage.
- The rival's teams for Johto and Hoenn starters (`src/data/rival_parties.h`) are not listed.
- It says nothing about how hard a battle is. Play it.
