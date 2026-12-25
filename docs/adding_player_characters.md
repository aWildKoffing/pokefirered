# Adding a playable character

Worked example: the Cooltrainer (`PLAYER_CHARACTER_COOLTRAINER_M`). To see every place it touches:

```bash
grep -rnE "COOLTRAINER_M\b|CooltrainerM\b" include/player_character.h include/constants/trainers.h include/graphics.h include/data.h src/player_character.c src/pokemon.c src/data.c src/data/object_events/player_characters.h src/data/graphics src/data/trainer_graphics | grep -i player
```

## 1. Art

Everything for one character is in `graphics/player_characters/NAME/`. All images are indexed PNGs with 16 colours, position 0 transparent. Copy `cooltrainer_m` and edit it.

| File | Size | Frames |
|---|---|---|
| `normal.png` | 144x32 | stand down, up, left; walk down x2, up x2, left x2 |
| `surf_run.png` | 224x32 | sit down, up, left; run down x3, up x3, left x3; head turned left and right |
| `bike.png` | 288x32 | the order of `normal.png`, 32 wide |
| `item.png` | 288x32 | taking out a Poké Ball x5; VS Seeker x4, 32 wide |
| `fish.png` | 384x32 | left x4, up x4, down x4, 32 wide |
| `vs_seeker_bike.png` | 192x32 | item frames 0, 1, 5, 6, 7, 8 on the bike |
| `fly.png` | 64x128 | on the bird: flying out, flying in |
| `map_icon.png` | 16x16 | head on the town map |
| `back.png` | 64x256 | throw x3, then standing |
| `front.png` | 64x64 | battle portrait. Also used in Oak's speech |
| `credits.png` | 64x256 or 64x384 | 4 or 6 frames, facing left |

`map.pal` is the palette of the map images and the icon, and `reflection.pal` a paler copy. `front.pal` and `back.pal` belong to their images. A `.pal` must hold the same colours, in the same order, as its PNG.

Two rules make the colour choice and the shared sprites work:

- **Clothes** that change colour use positions 11 (light) and 12 (dark) in the map, back and credits images, and 12 and 13 in the portrait. Nothing else may use them there: give the portrait's Poké Ball a red of its own.
- **Map palette** positions 6, 7, 9, 10 and 15 must stay as they are, because the surf blob and the Fly bird use them.

[tools/player_characters](../tools/player_characters/README.md) makes the map images, their palettes and the credits run from an NPC's walking sprite and a few settings, and `check` finds wrong sizes and palettes in all of them. The portrait and the back sprite are drawn by hand.

For back sprites, start from an official one: `graphics/trainers/back_pics` here and in pokeemerald. The Cooltrainer's is based on Steven's, with new hair and cuffs. The hand of the first throw frame must fit the held Safari Ball, which is drawn behind it at `heldBallX`, `heldBallY` (src/player_character.c); Red's and Leaf's hands fit 23,11 and 23,13. Outline the shaded side in black and the lit side in a dark shade of its own colour, as Red's and Leaf's are. The throw frames are in one of two orders: most use `sBackAnims_RSBrendan` (throw x3, standing); the Hiker uses `sBackAnims_Pokedude` (standing, throw x3).

## 2. Code

In each file, copy the Cooltrainer's entry and rename it.

| File | Add |
|---|---|
| `include/player_character.h` | `PLAYER_CHARACTER_...` at the end of the list. The number is saved, so never reorder them. |
| `src/player_character.c` | The icon, Fly and credits art, and the entry in `sPlayerCharacters`. `.originalColor` is the choice that keeps the palettes as drawn. |
| `src/data/object_events/player_characters.h` | The map art, `PLAYER_CHARACTER_GRAPHICS(...)`, and a line in each of the three tables |
| `include/constants/trainers.h` | `TRAINER_PIC_...` and `TRAINER_BACK_PIC_...` |
| `include/graphics.h`, `src/data/graphics/trainers.h` | Portrait, back sprite and their palettes |
| `src/data/trainer_graphics/front_pic_tables.h`, `front_pic_anims.h` | As for any portrait (docs/adding_overworld_sprites.md, step 5) |
| `src/data/trainer_graphics/back_pic_tables.h`, `back_pic_anims.h`, `src/data.c`, `include/data.h`, `src/pokemon.c` | The back sprite's tables |
| `src/strings.c` | The name in the menu, 11 letters at most |
| `tools/playtest/playtest.py` | `PLAYER_CHARACTERS`, for its `intro` command |

The menu in Oak's speech lists the characters of the chosen gender by itself. It has room for six, and both genders have six now.
