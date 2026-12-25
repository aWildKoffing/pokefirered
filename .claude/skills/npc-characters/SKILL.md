---
name: npc-characters
description: Add or change a character the player meets (a rival, story character, Rocket Admin or other trainer) in pokefirered, with map sprite, battle portrait, team, placement and dialogue. Use when asked for a new NPC or trainer with custom art, to redraw an existing one, to replace a generic trainer with a named one, or to design a trainer's team. Not for characters the player controls; that is player-characters.
---

# Characters the player meets

Read these first; this skill does not repeat them:

- `docs/adding_overworld_sprites.md`: the images, palettes and code entries.
- `tools/npc_characters/README.md`: both tools' commands.
- The `playtest` skill, before running the game.
- `docs/tracking/storyline-changes.md`: who exists and what they want.

`T` below is `python3 tools/npc_characters/npc_characters.py`.

## Workflow

1. **Ask what is missing** from: age and build, skin, hair, clothes and colors, attitude, one or two portraits (early and
   late game), where and when they appear, team style, what they say, any gift. The user often has a real person in mind.
2. **Portrait first**, then the map sprite from it. The other order meant redesigning twice.
3. Show **about three drafts** beside the existing cast, at game size and enlarged, with your pick and why. Expect several rounds.
4. `$T add`, then `make`, then `$T check NAME --rom`.
5. **Team and script** (below), then play it.
6. Tracker entries, per CLAUDE.md: the art, the battle, and the story in `storyline-changes.md`.

## Drawing a portrait

**Build it from official pixels.** Portraits drawn from nothing were rejected as "less crisp". Take a body whose pose fits, a
head, and recolor them, keeping the original shading. `$T gallery portrait` shows them all.

Work in a scratch script, so that every change can be repeated and undone:

```python
import sys; sys.dont_write_bytecode = True
sys.path.insert(0, 'tools/npc_characters')
from npc_characters import *
_, palette = portrait('leader_brock')
frame = blank(64, 64)
take(frame, 'leader_brock', (0, 0, 64, 64), {i: i for i in range(16)})  # part, and old position: new position
palette[5], palette[6], palette[10] = (90, 131, 189), (65, 90, 139), (139, 172, 213)  # green trousers to denim
paste(frame, art("""
.44.
4114"""), 30, 20)                                                        # single pixels, as positions
save_portrait('draft', frame, palette, Path('/tmp/drafts'))              # an existing folder; leave it out for the real one
```

Parts that worked:

| Part | From |
|---|---|
| Broad adult, one hand in the pocket, ball in the other | `leader_giovanni` (Nick, Yang) |
| Hands on hips; also under crossed arms | `leader_brock` (Ben, later) |
| Kneeling with a ball | `elite_four_sidney` (Ben) |
| Open coat | `elite_four_drake` (Rocket Admin) |
| Baggy jeans | `aqua_admin_m`; or widen the legs from the knee down by 1-2 pixels |
| Hand gripping a ball, raised, long sleeve | `collector` |

What the reviews of five characters taught:

- **Never invent a hand.** Take a whole official arm. A held ball has fingers *in front of* it; drawn on top of a hand it looks
  served on a platter. If a grip will not work, a tossed ball always does.
- **Black only for the outer outline.** Lines inside the body are the dark shade of the cloth. Arms outlined in black look like
  a robot's.
- **Head:** the crown is wide and flat on top. A narrow top on a wide jaw is an egg.
- **Hair:** clumps of 4-6 pixels with a light, middle and dark shade. Dots look like a sponge, and dark lines like a brain. The first
  draft usually has too much hair.
- **Eyes** have white and a black pupil on everyone, whatever their ethnicity. Small eyes and a longer jaw make an adult.
- **Attitude is brows and mouth.** Brows slanted to the nose: confident. One raised: cocky. A smirk is two pixels of teeth and one
  dark pixel a row higher at one end; four pixels of teeth are already a wide grin.
- **Shirt and trousers from different bodies** must share a center line, or the hip sticks out.
- If it still looks like the official character, change the silhouette, not only the colors.
- **15 colors go quickly:** skin 3, brown outline, black, white, and 3 for each piece of clothing. Share them: the ball's red with a
  red shirt, the hair outline with the skin outline.

## Drawing the map sprite

`$T gallery map` shows every NPC with its palette. Start from the one closest in hair and clothes, that uses the palette you
want, and rewrite the parts that differ as text from `$T look map NAME`. Frames 4 and 6 are 3 and 5 with the other foot; they can be
mirrored bodies under the same head.

- **Pick the palette by the colors that must be right.** None of the shared ones has brown skin, or green and blue
  together. Show the user the options before drawing nine frames.
- **An own palette** (`--own-palette`) uses the game's one spare slot. That character cannot share a map with Yang, the Seagallop, the
  S.S. Anne or the Meteorite.
- One row of skin between the eyes and anything black below, or they merge. A moustache as one black bar reads as a mouth:
  leave a gap under the nose.
- Judge it at game size. Only the hair's outline, the main colors and one feature survive.

## Code and naming

- Names are who, then where: `TRAINER_YANG_ROUTE19`, `sParty_ChallengerYangRoute19`.
- **Replacing a generic trainer: rename everything at once.** The trainer ID, `sParty_`, script and text labels and `LOCALID_`, keeping the
  numbers. The user asked for it in three separate rounds for Archer. The ROM must be identical before and after a rename:
  compare `sha1sum pokefirered.gba`.
- New trainer IDs go before `NUM_TRAINERS`. Check other branches for the same number.
- Prize money is 4 x the last Pokemon's level x the class rate (`src/battle_main.c`). Compare it with the nearest gym leader.

Examples to copy:

| Need | Where |
|---|---|
| Appears after an event, gone at the next map load once done | `Route19_OnTransition` with a `FLAG_TEMP_*` as the object's flag |
| Losing continues the scene: no whiteout, party healed | `trainerbattle_earlyrival` with `RIVAL_BATTLE_HEAL_AFTER`, `Route19_EventScript_Yang` |
| A gift that cannot be lost to a full bag | the same script: `checkitemspace`, and a flag set only when given |
| Walks away or fades out after the battle | `PokemonTower_7F_EventScript_Archer`, `MtMoon_B2F_EventScript_Ben` |

Text boxes show two lines of about 35 characters: `\n` starts the second, `\l` scrolls to a third, `\p` clears.

## The team

```bash
python3 tools/npc_characters/teams.py trainers FuchsiaCity_Gym Route19     # levels around the spot
python3 tools/npc_characters/teams.py suggest 42 --unused-below 40
python3 tools/npc_characters/teams.py check NIDOKING:42:EARTHQUAKE,SLUDGE_BOMB,BRICK_BREAK,SHOCK_WAVE ...
```

Ask for the character's play style before proposing one. The user prefers good, varied Pokemon with real synergy to a theme or a
gimmick. For someone who returns, let the team grow: Archer's Koffing becomes his Weezing, his Golbat a Crobat.

## In the game

**Walking frames.** On a map with a free 3x3 area, give a person the sprite, `MOVEMENT_TYPE_WALK_SEQUENCE_UP_RIGHT_DOWN_LEFT`
and ranges of 2, starting at the area's bottom left tile. It never stops walking, so 90 screenshots show every frame;
a wandering person mostly stands still.

```bash
P="tools/playtest/playtest.py -s npc"
$P "sav OLD.sav" "travel ViridianCity 13,23"
A=(); for i in $(seq 1 90); do A+=("wait 5" "shot /tmp/walk$i.png"); done; $P "${A[@]}" > /dev/null
$T frames NAME /tmp/walk*.png
```

The north bank of Viridian's pond (14-16,25) also shows the reflection, which matters for an own palette.

**Battles far into the game.** Rather than play there, put this into the script of a person near an old save, then talk to them:

```
	callnative ZeroPlayerPartyMons
	givemon SPECIES_TYPHLOSION, 42
	setflag FLAG_DEFEATED_KOGA
	warp MAP_ROUTE19, 12, 12
	waitstate
```

- Test before and after the event, win, loss, a full bag, talking again, and leaving and coming back.
- **Difficulty:** about three battles with an ordinary party at that point in the game, in parallel sessions. The autopilot's results compare
  builds; a person plays better.
- Look at the text color, the portrait, and the map sprite's colors after the battle.
- These edits are test scaffolding. Copy the files first, put them back, rebuild, and look at `git status`.

## Pitfalls

- **A save keeps the people of its own map.** Loaded there, a changed character still has the old sprite: leave the map and return.
- **Watch the whole scene, not only its result.** Yang's was the first battle that heals after a loss outside Oak's lab, and
  Oak's tutorial lines appeared in it.
- **Change what was asked, nothing else**, and keep the version the user last saw, to go back to it. Yang's portrait went back two
  versions.
- The user may switch branches or commit while you work. Check `git branch --show-current` before every edit.
- `tools/agbcc` and `__pycache__`: see the `playtest` and `player-characters` skills. That one also has more on hands, faces and outlines.
