# player_characters

Makes and checks the art of the extra player characters in `graphics/player_characters`. [docs/adding_player_characters.md](../../docs/adding_player_characters.md) lists everything a new character needs; this tool makes the map sprites and the credits run, which are most of the frames.

It needs Python 3 and Pillow (`python3 -m pip install Pillow`). Run it from the root of the repo.

| Command | What it does |
|---|---|
| `look SPRITE` | Prints an NPC's map sprite as palette positions, to write settings from |
| `make NAME ... [--out DIR]` | Makes the art from the settings in `characters.py`. **It overwrites those files**, in `graphics/player_characters/NAME` unless `--out` is given |
| `check [NAME ...] [--holes] [--rom]` | Looks for missing files, wrong sizes, and palettes that don't match or don't work with the surf blob, the Fly bird or the color choice. `--holes` lists clear pixels inside the sprites; some are real gaps, as between the legs. `--rom` compares the map sprites with the built ROM |
| `sheet [NAME ...] [--against REF] [--out DIR]` | Draws a page with every frame and color choice, in `playtests/player_characters` (ignored by Git). `--against` draws only the images that differ from a commit, before and after |
| `save NAME[,COLOR] FILE.sav OUT.sav` | Puts the character into a copy of a save, to see it in any part of the game |

```bash
python3 tools/player_characters/player_characters.py check --rom
```

## What it makes

`make` writes `normal`, `surf_run`, `bike`, `item`, `fish`, `vs_seeker_bike`, `fly` and `map_icon`, with `map.pal` and `reflection.pal`, and `credits.png` if the settings have `credits`. The walking frames are the NPC's own with new colors. For the other poses, the NPC's head goes on Red's body and Red's clothes are recolored. The credits run is Red's or Leaf's body with a head drawn as text.

It does not make the portrait (`front`) or the back sprite (`back`): those are drawn by hand. Brendan, May and the boy Cooltrainer have no settings, because their art was made in other ways, but `check` and `sheet` work for them.

After changing the tool, run `make` for every character in `characters.py`. It should print `no changes` for each.

## Adding a character

1. `look SPRITE` for the NPC. The file must have the nine standing and walking frames.
2. Add an entry to `characters.py`. The Youngster's is the simplest.
3. `make NAME`, then `sheet NAME`, and repeat until it looks right. `make` says which colors of the NPC have no position yet.
4. Fix single pixels with `touch_up`, not in the PNG, or the next `make` undoes it.
5. Continue with docs/adding_player_characters.md, then `check NAME --rom`.

### Map sprite settings

| Setting | Meaning |
|---|---|
| `source` | The NPC's sprite in `graphics/object_events/pics/people` |
| `background` | The NPC's palette in `graphics/object_events/palettes`; only its clear color is used |
| `positions` | NPC palette position: position in the new palette. Skin (1-4) and black (15) stay |
| `colors` | The new palette's colors at positions 5, 8 and 11-14. 11 and 12 are the clothes that the player's color choice changes. 6, 7, 9, 10 and 15 belong to the surf blob and the Fly bird: 9 is white and 10 light grey, and both can be used |
| `body` | Exceptions to `positions` in part of the body: from a row down, and optionally only for one `facing` (`D`, `U`, `L`) or some `columns`. For a color that the NPC uses for both hair and clothes |
| `head` | `last_row` of the face. `lower_by`: 1 if the NPC's face is a pixel higher than Red's. `hair` and `hair_last_row`: positions that belong to the hair further down. `hair_columns`: only within these |
| `shirt` | Light and dark. `sleeves` and `pack` default to it; for bare arms use `(2, 3)`. `outline` defaults to its dark one |
| `legs` | Bands of (first row below it, light, dark). For shorts: the shorts, then skin, then shoes |
| `touch_up` | `{sheet: [(frame, x, y, position)]}` |

### Credits settings

| Setting | Meaning |
|---|---|
| `body` | `red` or `leaf` |
| `shirt`, `legs`, `skirt`, `socks`, `pack` | Positions for each part, in the order of the existing entries. `shorts=True` gives Red bare legs |
| `colors` | Positions 1-7 and 11-14. 8, 9 and 10 are greys and white |
| `head`, `head_at` | The head, and where it goes. The letters are in `HEAD_KEY` in `player_characters.py`: `L` `M` `D` `O` hair from light to outline, `s` `t` `u` skin, `A` `B` the player's color, `w` `g` `k` white, grey and black |
| `red_head` | Instead of `head`: keeps Red's cap and hair with other colors |
