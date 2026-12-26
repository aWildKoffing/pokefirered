---
name: player-characters
description: Add, change or review a playable character's art (map sprites, back sprite, portrait, credits run, palettes) in pokefirered. Use when asked for a new playable character, a fix to an existing one's sprites, or pixel art edits in graphics/player_characters. Covers the tool in tools/player_characters, drawing back sprites by hand, and checking the result in the game.
---

# Playable characters

Read these first; this skill does not repeat them:

- `docs/adding_player_characters.md`: every image, size, palette rule and code change.
- `tools/player_characters/README.md`: the tool's commands and settings.
- The `playtest` skill, before running the game.

## What makes what

| Art | How |
|---|---|
| Map sprites, Fly, town map icon, map palettes | `make`, from settings in `characters.py` |
| Credits run | `make`: body from settings, head drawn as text |
| Back sprite, portrait | By hand. This is where the time and the review rounds go |

Never edit a PNG that `make` writes: use `touch_up`, or the next `make` undoes it.

## Workflow for a new character

1. **Settings.** `look SPRITE`, add an entry to `characters.py`, `make NAME`, `sheet NAME`, look at the
   page, repeat. About 12 lines and three tries gave a trial Picnicker every map frame.
2. **Portrait.** The class's own, with the clothes that change color moved to positions 12 and 13.
3. **Back sprite.** See below. Do one character, show the user, then do the rest.
4. **Code**, from the doc. Oak's menu has room for six characters per gender, and both are full.
5. **Checks.** `make -j"$(nproc)"`, then `check --rom`, then look at it in the game (below).
6. **Tracker** entry, per CLAUDE.md.

## Back sprites

Start from official ones (`graphics/trainers/back_pics`, and pokeemerald's Brendan, May, Steven and Wally),
and open the class's portrait beside them: hat, beard, bag and build must match it.

Work in a scratch script, not an image editor, so that each change can be repeated and undone:

```python
import sys; sys.dont_write_bytecode = True
sys.path.insert(0, 'tools/player_characters')
from player_characters import read_frames, read_palette, save_frames
path = 'graphics/player_characters/hiker/back'
frames, palette = read_frames(path + '.png', 64, 64), read_palette(path + '.pal')
for y in range(30, 42):  # the hand in the 4th frame, as palette positions
    print(y, ''.join('%x' % v if v else '.' for v in frames[3][y][44:]))
frames[3][38][50] = 2    # frame, row, column
save_frames(path + '.png', frames, palette, stacked=True)
```

What the user's reviews of the first eight taught, in the order the faults were noticed:

**Hands and arms**
- **The held ball is drawn behind the sprite.** Fingers must overlap it, or it floats beside the hand. If the
  hand is good and the ball is not in it, move `heldBallX` and `heldBallY` instead of redrawing.
- **Take a whole arm, not a hand.** Each official hand suits its own arm. Red's has a high knuckle that his
  wristband hides: on a bare, steeper arm it became a hump. The Youngster's wrist crease, fine on a
  thin arm, looked like a broken wrist on the Hiker's thick one.
- The outer edge from shoulder to fingertips is one line. A step of a pixel at the wrist or elbow
  reads as a wobble. Both ends must meet the body: no gap at the shoulder.
- The notch under the thumb is shallow with a flat top. A deep or pointed one looks wrong.
- Arms that already work: May's raised arm (Battle Girl, Lass and Cooltrainer (girl) have it, recolored), and the
  Youngster's outstretched hand.

**Build**
- Arms, neck and shoulders fit the body in *every* frame. The Hiker's arm looked thin in just one.
- An adult needs a visible neck. A head sitting on the collar looks like a child.
- What is behind something is hidden: a backpack covers most of the far shoulder.

**Head**
- The eye has white and a black pupil in every frame. A fringe or hat outline in black merges with the
  pupil, so give it the dark shade of the hair.
- The profile goes forehead, bridge, nose, mouth, chin, without a dent at the nose. Glasses go around the eye and
  reach the ear.
- Long hair narrows towards the ends.

**Outline**
- Black on the shaded side (left and below), a dark shade of its own color on the lit side.
- Closed all the way round. Red's hat has a light edge at the top right, but the user read that on new hats as
  unfinished.
- No skin outside it. Look at the neck, the fingertips and both sides of the face.

**Detail**
- Large plain shapes look childish next to official art. Give bags and clothes a light, a middle and a dark
  shade, with straps, buckles and seams.

## Before showing it

- Look at it enlarged *and* at the size on the `sheet` page. Specks show in one, wrong proportions in the other.
- Put it beside Red, Leaf and the other characters in the same pose. Most faults only show in comparison.
- Check that only the frames you meant to change did: `sheet NAME --against HEAD`. Keep a copy of the last
  version the user saw, because `HEAD` may be older.
- **Change what was asked, nothing else.** Fixing "the arms" on everyone also changed one the user liked, and it had
  to be put back. If another character has the same fault, say so, or fix it and name it.
- The user counts frames from 1, in the order of the file. Most have throw, throw, throw, standing; the Hiker has
  standing first.

Then send the user a before and after image for each character changed, and one from the game.

## In the game

Test any part of the game by putting the character into a copy of an old save. Runs in `playtests/` have them,
from the first badge to the eighth; the folder is in the main checkout, not in a worktree.

```bash
python3 tools/player_characters/player_characters.py save hiker,green OLD.sav /tmp/hiker.sav
tools/playtest/playtest.py -s hiker "sav /tmp/hiker.sav" "menu card" "shot /tmp/card.png"
```

**The throw** is the one that matters. The Safari Zone is the best place: the sprite stays on the spot and
holds the ball. From a save with Fuchsia City in reach:

```bash
P="tools/playtest/playtest.py -s hiker"
$P "sav /tmp/hiker.sav" "travel FuchsiaCity_SafariZone_Entrance" "goto 4,3" "walk U1" talk "press A" talk talk
$P hunt "wait 60"
A=(); for i in $(seq 0 9); do A+=("wait 8" "shot /tmp/throw$i.png"); done
$P "press A" "wait 60" "press A" "${A[@]}"
```

In other battles the sprite slides off the screen as it throws. In a wild battle, `press A` at "Wild ...
appeared!" and take a shot every 4 frames.

**Also look at**, for a new character: walking, running, bike, surfing, fishing, Itemfinder and VS Seeker, Fly,
the town map, the Trainer Card, a trainer battle's intro, the Hall of Fame and the credits, and a new game with
each color (`new "intro NAME RIVAL [GIRL] HIKER GREEN"`). After a change to one image, look at the screens
that use it.

Give each character its own session (`-s`) and run them at the same time, up to about ten: twenty throws take ten
seconds.

## Pitfalls

- `python3 -m py_compile` and imports leave `__pycache__`, which is not ignored. Look at `git status` before
  `git add -A`.
- A new worktree has no `tools/agbcc`: see the `playtest` skill.
- `PLAYER_CHARACTER_*` numbers are stored in saves. Add at the end; never reorder.
- Link play is out of scope (user decision, 2026-12-25): partners see Red or Leaf.
