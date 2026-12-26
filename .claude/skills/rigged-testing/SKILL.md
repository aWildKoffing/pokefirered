---
name: rigged-testing
description: Check a rule, screen or fix in pokefirered by editing the running game's memory (set HP, levels, status, flags, items, money, or warp) with tools/playtest/rig.py. Use to verify one specific mechanic in a state that is slow or rare to reach by playing, or to compare a build before and after a change. Never use it during a playtest, or for anything about difficulty, balance, pacing, money or player experience; that is playtest.
---

# Rigged tests

A playtest asks "what is this like to play?". A rigged test asks "does this rule do what the code
says?". `tools/playtest/rig.py` is `playtest.py` plus commands that write to the game's memory. The
`playtest` skill explains the shared commands; `rig.py --help` lists the rest.

## Choose first

| Question | Tool |
| --- | --- |
| Is this battle, gym, route or mode too hard or too easy? | `playtest.py` |
| Is there enough money, experience, or a hint in the right place? | `playtest.py` |
| Does a whole stretch of the game work when played? | `playtest.py` |
| Does the leader skip his Potion at low HP in Hard Mode? | `rig.py` |
| What happens at the level cap, with a full box, at 0 coins, with the 8th badge? | `rig.py` |
| Does this late-game screen or text look right? | `rig.py` |
| Did the fix change the behaviour, and nothing else? | `rig.py`, on both builds |

If the state can be reached in a few minutes from an existing save in `playtests/*/saves/`, play it
instead. If the user asks for a playtest, do not switch to this tool because the run is slow, stuck,
short of money or lost: those are its results.

## Rules

1. **State the rule first:** what should happen, what should not, and the code that decides it.
2. **Change as little as possible.** Every extra change is another reason why the result might not
   hold in the real game.
3. **Rig the state, not the event.** Set the HP, then let the battle run; stand before the trigger, then
   walk into it. Do not write the outcome.
4. **Run a control:** the old build, or the other mode. A test that cannot fail proves nothing.
5. **Test the neighbours** that must not change, such as Normal Mode or another trainer class.
6. **Label it.** In reports and trackers write "rigged" and what was set in memory. Never add the result
   to win rates, and never use it as an argument for or against a balance change.

The tool keeps the two apart: its sessions are in `build/rig/`, its output in `playtests/rigged/NAME/`, and
each change is logged as RIGGED. It reads saves from playtest runs but refuses to write there, and
`playtest.py` refuses saves from `playtests/rigged/`. Do not work around that.

## Before and after a change

Keep the old build, make the change, then run both at once. Each session needs its own name:

```bash
mkdir -p build/rig/old && cp pokefirered.gba pokefirered.elf build/rig/old/
# edit, make
SAVE=playtests/RUN/saves/before-Giovanni.sav
RIG_BUILD=build/rig/old tools/playtest/rig.py -s old "sav $SAVE" "record boss-healing" "talkto 8" &
tools/playtest/rig.py -s new "sav $SAVE" "record boss-healing" "talkto 8" &
wait
```

Then, for each turn and session: `"mon LAPRAS hp=900/900 atk=1 spa=1" "foe hp=5%" "fight 4"`. The player
survives and barely hurts the opponent, so the opponent's choice is all that varies.

`RIG_BUILD` changes the ROM and symbols only. Names of flags, items and maps come from the current
source, so it does not suit an old build with other IDs or save layout.

## Traps

- The opponent chooses its action when your prompt appears. `foe hp=5%` at the prompt affects its choice
  on the **next** turn, so repeat it for a turn or two before you conclude anything. Set while the
  battle is still starting, it counts from the first turn.
- Trainers hold items back: the second one is used only when few of their Pokemon are left
  (`ShouldUseItem`, src/battle_ai_switch_items.c). One heal and then none is normal.
- HP bars and status icons on screen are redrawn at the next change, not when you set the value.
- `level=` sets experience and stats too, but no moves are learned and nothing evolves.
- Do not set HP to 0 in battle; the tool refuses, because nothing handles the faint.
- Flags often come in groups. Nuzlocke Mode is `FLAG_SYS_HARD_MODE` and `FLAG_SYS_NUZLOCKE_MODE`
  together, and a badge flag does not set the "leader beaten" flag. Read the script first.
- Many flags and variables are only read when a map loads: leave and come back, or `warp`.
- `warp` saves in-game first, and can put you somewhere no player can stand. Walk to the trigger.
- `poke` is for what has no command yet. Take offsets from the struct in `include/`, never from memory.
  If you need the same one twice, add a command to `rig.py`.

## Extending it

Anything that writes to memory belongs in `rig.py`, never in `playtest.py`. A chore that any player
does belongs in `playtest.py`, which `rig.py` inherits.
