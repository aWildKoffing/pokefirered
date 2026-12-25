# Adding an overworld sprite

Worked example: the Rocket Admin (`OBJ_EVENT_GFX_ROCKET_ADMIN`), a copy of `rocket_m` with new art. To see every place it touches:

```bash
grep -rnE "ROCKET_ADMIN\b|RocketAdmin\b|rocket_admin" spritesheet_rules.mk include src | grep -vi team
```

Line numbers below are from when this was written. If they have moved, search for the names.

**Quick way:** once the art is drawn, `python3 tools/npc_characters/npc_characters.py add NAME --map --text male --portrait` makes the changes in steps 2 and 5 (and 7, with `--own-palette`), and `check NAME --rom` looks for mistakes after a build. See [tools/npc_characters](../tools/npc_characters/README.md). The steps below explain what they do. For a character the player controls, see [adding_player_characters.md](adding_player_characters.md).

## 1. Draw the PNG

Copy an existing sprite that already uses the palette you want and has nine frames (blue: `bill`, white: `rocket_m`), then edit the copy:

```bash
cp graphics/object_events/pics/people/rocket_m.png graphics/object_events/pics/people/NEW_NAME.png
```

The sheet is 144x32: nine frames of 16x32, in this order.

| 0 | 1 | 2 | 3, 4 | 5, 6 | 7, 8 |
|---|---|---|---|---|---|
| stand down | stand up | stand left | walk down | walk up | walk left |

Right is frames 2, 7 and 8 mirrored, so an asymmetric detail swaps sides. Walking frames sit one pixel lower than standing frames.

**Keep the copied palette, including its order.** The game stores colour *positions* (0-15), not colours, and NPCs share four palettes (`graphics/object_events/palettes/npc_*.pal`). Position 0 is transparent.

| Palette | Skin (1-4) | 5-7 | 8-10 | 11-13 | Example |
|---|---|---|---|---|---|
| `npc_blue` | same in all | yellow | purple | orange | `youngster` |
| `npc_pink` | | pink | blue | grey | `gym_guy` |
| `npc_green` | | gold | green | magenta | `blue` |
| `npc_white` | | tan | red | grey | `rocket_m` |

Position 14 is white and 15 is black in all four. In an editor such as LibreSprite, stay in Indexed mode and do not add, sort or remove palette colours. RGB PNGs fail the build ("unsupported color type"), but a reordered palette builds and shows wrong colours in the game.

Check the file against the sprite you copied. It should print `P (144, 32) True`:

```bash
python3 -c "from PIL import Image; a,b=[Image.open('graphics/object_events/pics/people/%s.png'%n) for n in ('NEW_NAME','rocket_m')]; print(a.mode, a.size, a.getpalette()[:48]==b.getpalette()[:48])"
```

## 2. Wire it in

In each file, copy the `rocket_m` / `RocketM` entry and rename it.

| File | Add |
|---|---|
| `spritesheet_rules.mk:226` | Build rule with `-mwidth 2 -mheight 4` (the frame size in 8x8 tiles) |
| `include/constants/event_objects.h:158` | `OBJ_EVENT_GFX_...` with the next free ID, and raise `NUM_OBJ_EVENT_GFX` by one. IDs must stay below 240. |
| `src/data/object_events/object_event_graphics.h:120` | `gObjectEventPic_...`, the image data |
| `src/data/object_events/object_event_pic_tables.h:946` | `sPicTable_...`, the nine frames |
| `src/data/object_events/object_event_graphics_info.h:1426` | `gObjectEventGraphicsInfo_...`, the sprite's properties |
| `src/data/object_events/object_event_graphics_info_pointers.h:153` and `:313` | The declaration, and the ID-to-info entry |
| `src/dynamic_placeholder_text_util.c:88` | Dialogue colour: `NPC_TEXT_COLOR_MALE` (blue) or `_FEMALE` (red). Without it, text is black. |

- **Palette:** in `graphics_info.h`, `.paletteTag` and `.paletteSlot` must match the palette you drew with: blue is `PALSLOT_NPC_1`, pink `_2`, green `_3`, white `_4`. Brittany's entry was copied from the Rocket Admin's (white) and changed to blue.
- **Dialogue colour:** each row holds two IDs, even then odd. An even ID starts a new row. The next odd ID fills the second value of the last row: Brittany (153) shares the Rocket Admin's (152) row.

## 3. Use it

Set `"graphics_id": "OBJ_EVENT_GFX_..."` on a person in `data/maps/MAP/map.json`, or pick it in Porymap.

## 4. Build and check

```bash
make -j"$(nproc)"
```

In the game, look at all four directions, walking and standing, and talk to the character to check the text colour. The Rocket Admin was tested by temporarily giving its `graphics_id` to an NPC in `data/maps/CeruleanCity_PokemonCenter_1F/map.json` with `MOVEMENT_TYPE_WANDER_AROUND`.

If you load a save made on the same map, the character keeps the old sprite, because the save also stores the people on the map (`SaveObjectEvents`, `src/load_save.c:176`). Leave the map and come back to see the new one.

## 5. Battle portrait (optional)

A portrait is a separate image from the map sprite: one 64x64 indexed PNG with its own 16-color palette, position 0 transparent. Example: `TRAINER_PIC_ROCKET_ADMIN`.

Copy an existing portrait and its palette, then edit both:

- `graphics/trainers/front_pics/NEW_NAME_front_pic.png`: the image
- `graphics/trainers/palettes/NEW_NAME.pal`: the colors the game uses, in the same order as in the PNG. If you change a color in one, change it in the other.

There is no build rule to add. In each file, copy the last entry and rename it:

| File | Add |
|---|---|
| `include/constants/trainers.h:169` | `TRAINER_PIC_...` with the next number |
| `include/graphics.h:2594` and `:2764` | `extern` lines for the image and the palette |
| `src/data/graphics/trainers.h:445` | The image and palette data |
| `src/data/trainer_graphics/front_pic_tables.h:167`, `:320` and `:489` | One more `{.size = 8, .y_offset = 1}` line at the end of `gTrainerFrontPicCoords`, a `TRAINER_SPRITE` and a `TRAINER_PAL` |
| `src/data/trainer_graphics/front_pic_anims.h:741` and `:976` | `sAnims_...`, and its table entry |

The `gTrainerFrontPicCoords` lines have no names, so that one is easy to miss. The table needs one line per portrait.

Use it by setting `.trainerPic` on a trainer in `src/data/trainers.h`.

## 6. Trainer class (optional)

The class is the title before the trainer's name in battle. Example: `TRAINER_CLASS_ROCKET_ADMIN`.

| File | Add |
|---|---|
| `include/constants/trainers.h:318` | `TRAINER_CLASS_...` with the next number |
| `src/data/text/trainer_class_names.h:110` | The title, 12 characters at most |
| `src/battle_main.c:470` | Prize money: 4 x the level of the last Pokemon x this number. Without an entry it is 5. |

Use it by setting `.trainerClass` on a trainer in `src/data/trainers.h`.

## 7. A palette of its own (optional)

Only when none of the four shared palettes fits. Example: Yang, because none of them has brown skin. The game has one slot for this, so two characters with different palettes of their own cannot share a map. The Seagallop, S.S. Anne and Meteorite use it too: the ferry harbors, Cinnabar Island, S.S. Anne's exterior and Birth Island's exterior.

| File | Add |
|---|---|
| `graphics/object_events/palettes/` | `NEW_NAME.pal`, with the colors in the same order as in the PNG, and `NEW_NAME_reflection.pal`, a paler copy for reflections in water |
| `src/data/object_events/object_event_graphics.h:124` | The two `gObjectEventPal_...` lines |
| `src/event_object_movement.c:473` | Two `OBJ_EVENT_PAL_TAG_...` values, using the next free numbers |
| `src/event_object_movement.c:505` | Both palettes in `sObjectEventSpritePalettes` |
| `src/event_object_movement.c:608` and `:628` | The reflection list, and its entry in `gSpecialObjectReflectionPaletteSets`. Without them, the reflection shows the wrong colors. |
| `src/data/object_events/object_event_graphics_info.h:1502` | `.paletteTag` set to the new tag, and `.paletteSlot` to `PALSLOT_NPC_SPECIAL` |
