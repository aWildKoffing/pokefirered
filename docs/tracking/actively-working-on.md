# Actively Working On

Items with implementation started but not yet fully tested/closed. Remove once verified done; move back to planned-features.md if paused with no code changes yet, or keep here if partially implemented.

Format per entry:
```
## [AW-N] Title
- Source: PF-N / BR-N / ad-hoc
- Status: In progress / Blocked / Needs testing
- Context: summary of changes made so far
- Remaining: what's left before this can be closed out
- Last updated: YYYY-MM-DD
```

---

## [AW-1] Physical/Special split by move
- Source: PF-4
- Status: Needs testing (playtest passed 2026-12-22, awaiting approval to close)
- Context: `u8 split` added to `struct BattleMove` (include/pokemon.h:249) with `MOVE_SPLIT` / `IS_MOVE_PHYSICAL` / `IS_MOVE_SPECIAL` / `IS_MOVE_STATUS` macros (:428-432). Call sites switched from type to split: `CalculateBaseDamage` type-boost items and atk/def selection (src/pokemon.c:2454, 2511, 2602), Hustle (src/battle_script_commands.c:1074), Counter/Mirror Coat damage tracking (:1826, :1841). Hidden Power = special. Commit f603969. Categories for all 356 moves were checked against modern games: all match except the two fixed below.
  - Branch `battle-damage-split-fixes` (off dev 95f0ff6), 6 commits 9e44353..f3c7fc7, fast-forward merged into dev 2026-12-20. ROM builds with them.
    1. Water Spout + Psycho Boost `.split = MOVE_SPLIT_SPECIAL` (they were defaulting to physical).
    2. Thick Fat halves `attack` as well as `spAttack` (src/pokemon.c `CalculateBaseDamage`), so physical Fire/Ice moves are covered.
    3. `MOVEEND_DEFROST` uses `TARGET_TURN_DAMAGED` instead of `specialDmg`, so physical Fire moves thaw the target.
    4. Removed `IS_TYPE_PHYSICAL` / `IS_TYPE_SPECIAL` (battle.h) and the now-redundant `MOVE_PAIN_SPLIT` guard in `Cmd_datahpupdate`.
    5. New AI cmd 0x5E `get_move_split_from_result`. Used by Defense Up, Sp. Def Up, Counter and Mirror Coat on the target's last move.
    6. New AI cmd 0x5F `if_has_move_with_split` (target side reads BATTLE_HISTORY). Replaces target-type guesses in Attack Down, Sp. Atk Down, Light Screen, Reflect, Counter and Mirror Coat. All AI type lists removed.
- Remaining:
  - Decided 2026-12-20: keep commit 6. It accepts that, before the target uses a damaging move (and after each switch-in, since history clears), these checks take the random branch. Possible future tweak: fall back to comparing the target's Atk and Sp. Atk while there's no history.
  - Playtest: all passed, with controlled stats on the unmodified ROM (2026-12-22 on 234a849e3; details in (local, gitignored) `playtests/2026-12-22-REPORT.md`):
    - Physical: Bite, Crunch, Fire Punch. Special: Shadow Ball, Hyper Beam, Sludge Bomb, Water Spout, Psycho Boost.
    - Counter works against Bite and Crunch and fails against Shadow Ball and Sludge Bomb; Mirror Coat is the reverse. Thick Fat halves Fire Punch and Ice Punch. Fire Punch thawed 10 of 10. Reflect and Light Screen follow the split.
    - AI, 30 samples each. Nothing shown yet: 17/13 for both pairs. After Crunch: Reflect 25, Counter 30. After Shadow Ball: Light Screen 26, Mirror Coat 30.
  - Move category display split out to PF-16.
- Last updated: 2026-12-22

## [AW-2] Friendship bar on summary screen
- Source: PF-12
- Status: Needs testing (playtest passed 2026-12-22; one comment to remove)
- Context: Friendship bar sprites created beside the EXP bar (`CreateFriendBarObjs`, src/pokemon_summary_screen.c:2346). `UpdateFriendBarObjs` (:4469) maps 0-255 across 6 fill tiles at 43 pts/tile. Max friendship is special-cased to show a full bar (:4492, commit 4e5a1cbbd; verified in code and in play). Commits d64fbd5, 2f29d08 ("Friendship tweaks"), 4e5a1cbbd.
- Remaining:
  - Remove the stale `// ADD:` comment at :2345.
  - Playtest: passed (2026-12-22 on 234a849e3; details in (local, gitignored) `playtests/2026-12-22-REPORT.md`): empty at 0, half at 128, just short at 254, completely full at 255, no bar on an egg.
  - The bar is labelled "EXP": see BG-13.
- Last updated: 2026-12-22

## [AW-3] Level-up learnset revision (original 252)
- Source: PF-8
- Status: Needs testing (balance playtest)
- Context: Learnsets revised for the original 252 species (commit 7fe1b1c). Base stats tweaked in the same period (333c6c7).
- Playtest notes from one Totodile run to badge 6 (2026-12-22 on 234a849e3; details in (local, gitignored) `playtests/2026-12-22-REPORT.md`):
  - Ampharos learns ThunderPunch at 30, now physical, and Shock Wave only at 38. Flaaffy evolves at 30 and learns Shock Wave at 32, so evolving on time leaves ThunderShock as the only special Electric move for 8 levels. TM34 covers it.
  - Feraligatr has no level-up Water move between Water Gun (17) and Hydro Pump (58), the same gap as vanilla. TM03 covers it.
- Remaining: Balance pass through playtesting. Hoenn species learnsets not yet covered by this pass; decide whether they're in scope. PF-9 (TM learnsets) is still open.
- Last updated: 2026-12-22

## [AW-4] XP on capture (optional setting)
- Source: ad-hoc (interacts with PF-6)
- Status: Needs testing; intro prompt blocked
- Context: `FLAG_SYS_EXP_ON_CATCH` (include/constants/flags.h:1376), mirrored into `expOnCatch` (include/battle.h:537). The capture script awards XP when the setting is on (data/battle_scripts_2.s:79-82). A GBA Kid NPC in Oak's Lab toggles the setting (data/maps/PalletTown_ProfessorOaksLab/scripts.inc:1459-1484). Default is off. Commits on the experience-on-capture branch were merged, then fixed in 80353df.
- Playtest: the catch setting passed (2026-12-22 on 234a849e3; details in (local, gitignored) `playtests/2026-12-22-REPORT.md`): Totodile stayed at 1147 EXP on a catch with it off; Sentret went from 35 to 67 with it on.
- Remaining:
  - The intro Yes/No prompt is commented out in src/oak_speech.c:~1600-1655 ("flagset does not work here"). Likely cause: new-game init clears flags after the Oak speech. Either set the flag after save init, or drop the intro prompt and keep the GBA Kid as the only toggle.
  - Delete the dead commented-out code if the intro option is dropped.
- Last updated: 2026-12-22

## [AW-5] Rival cast: first appearances + canon rival rework
- Source: SL-1
- Status: In progress
- Context:
  - New trainers (include/constants/opponents.h:754-756, src/data/trainers.h:7426-7455): `TRAINER_BRITTANY_EARLY` (Viridian Forest, commit f33f37b), `TRAINER_NICK_CERULEAN` (suspicious music, Brendan pic, c076161), `TRAINER_MT_MOON_BEN` (Challenger class, custom moves, setup AI, c559f23).
  - Canon rival: victory text added, and battles reworked through SS Anne with per-starter variants for the 6 new starters (commit 9dbedae; since AW-10 these are parties in src/data/rival_parties.h, not trainer IDs).
- Playtest: Brittany, Ben and Nick battled and beaten (2026-12-22 on 234a849e3; details in (local, gitignored) `playtests/2026-12-22-REPORT.md`). Nick returns after losing: see BG-12.
- Remaining:
  - Jer and Yang have no trainers yet.
  - Canon rival variants for Pokémon Tower, Silph, Route 22 (late), Champion, and Champion rematch are still needed.
  - Trainer-ID capacity is resolved by AW-10: 54 IDs are free (746-799).
- Last updated: 2026-12-22

## [AW-6] Gym challenge rules
- Source: ad-hoc (related to PF-6 level caps)
- Status: Needs testing (playtest passed 2026-12-22; one decision left)
- Context: gym leaders + Giovanni and the Elite 4 revised (gym-leaders branch). Rule set, verified in code:
  - Party limit: an official outside the gym refuses a party larger than the leader's own (`GetPartySizeLimit`, src/scrcmd.c:2268). Pewter 2, Cerulean 3, Vermilion 3, Celadon 4, Fuchsia 4, Saffron 4. He stops checking once the leader is beaten. Commits 821caf0, face3e4, fixed in 42d86d0b9, Fuchsia and Saffron added in b657f42bd (see BG-6). Cinnabar and Viridian have no official.
  - One attempt: a blocker on the exit mat keeps the player in until the leader is beaten, in all eight gyms (data/scripts/gym_exit_blocker.inc; d0b09ad, f3122883a, PR 2). Saffron Gym no longer allows Escape Rope or Dig.
  - Reward: two copies of the leader's TM (e514533). Brock TM39, Misty TM03, Lt. Surge TM34, Erika TM19, Koga TM06, Sabrina TM04, Blaine TM38, Giovanni TM26.
  - Weather (2103aab): Pewter sandstorm, Cerulean rain, Celadon shade, Fuchsia fog, Cinnabar `WEATHER_SUNNY` (no effect, see PF-17). None in the others.
- Remaining:
  - Decide whether Cinnabar and Viridian should get an official too (their leaders have 4 and 5 Pokémon).
  - Playtest: passed in all eight gyms (2026-12-22 on 234a849e3; details in (local, gitignored) `playtests/2026-12-22-REPORT.md`): exit blocked before the leader and open after, two copies of the right TM, weather as listed. Cinnabar and Viridian were reached by warp with boosted stats, so their difficulty is untested.
  - Gym weather: the Viridian drought hang (BG-2) is closed with Viridian Gym set to `WEATHER_NONE`, and harsh-sun gyms are PF-17.
- Last updated: 2026-12-22

## [AW-7] Early-game progression & content rebalance
- Source: ad-hoc
- Status: In progress (early game through Cerulean/Celadon)
- Context: All starters added (Johto + Hoenn, dee3286). Encounter tables revised through Pokémon Tower / Power Plant (encounter-tables branch). Wild held items added to rare encounter slots (333c6c7). Early game reworked through Cerulean (0746497), with XP/difficulty curves (cfd51db41, 8b095e5). Mt Moon Rockets/fossils changed (c559f23, 7b7bb21). Mart offerings, Celadon Dept, and Game Corner tweaked (be89eac, 013ca14). Map collision fixes in Viridian Forest, Mt Moon, and others (0da8512, 3c006ca). Wild grass tables: early routes adjusted (c3f27fec3), Routes 12-18 and 21 reworked (519942484, PR 4). BR-4 has the full inventory.
- Remaining:
  - Extend the difficulty curve and rework past Cerulean.
  - Playtest results (2026-12-22 on 234a849e3; details in (local, gitignored) `playtests/2026-12-22-REPORT.md`):
    - Mt. Moon: both fossils can be taken and neither comes back.
    - Mean wild level over 40 encounters: Route 12 23.4, 13 24.3, 14 25.2, 15 25.5, 16 19.6, 17 24.2, 18 25.5, 21 North 29. That is about 15 below Koga's average of 40 (Sabrina 42), so these routes are poor training for them. Decide whether to raise them.
    - Route 21 South has a wild table but no grass tiles, so its table is never used (layout unchanged from vanilla).
- Last updated: 2026-12-22

## [AW-8] QoL batch
- Source: ad-hoc
- Status: Needs testing (playtest passed 2026-12-22; two decisions left)
- Context: Trade evolutions modified (5bf7cad). CUT trees removed from Kanto (662238d; the last three, in Celadon Gym, in f86f2135a), which de-emphasises HMs and fits the PF-3 Lantern direction. Oak gives 15 Poké Balls at start (211439a). Faster Nurse Joy (e20e6f8 + fix in 80353df). Johto Pokédex enabled at start (123d79e). Default player/rival name choices in the intro (401fa15).
- Playtest: passed (2026-12-22 on 234a849e3; details in (local, gitignored) `playtests/2026-12-22-REPORT.md`): default names, 15 Poké Balls, Johto species in the Pokédex, shorter Nurse Joy scene, Kadabra to Alakazam at 36, and no Cut tree in the way from Pallet to Fuchsia and Saffron.
- Remaining: Seven CUT trees remain in the Sevii Islands (Two Island, Three Island, Bond Bridge x2, Five Island, Five Isle Meadow x2): decide whether to remove them too. Decide whether the Cut HM/TM keeps any purpose now that Kanto's trees are gone.
- Last updated: 2026-12-22

## [AW-9] Pre-release cleanup (test scaffolding)
- Source: ad-hoc
- Status: Open — must close before any release build
- Context: `{ ITEM_RARE_CANDY, 99 }` in `gNewGamePCItems` (src/player_pc.c:102, `/*TODO remove after testing*/`, commit e8cac55). Untracked `memoryUsageStats.txt` in the repo root.
- Remaining: Remove the Rare Candies (or put them behind a debug build flag). Add `memoryUsageStats.txt` to .gitignore or delete it.
- Last updated: 2026-12-20

## [AW-10] Rival party chosen at runtime (trainer-ID capacity)
- Source: PF-15
- Status: Needs testing (playtest passed 2026-12-22, awaiting approval to close)
- Context (branch `feat/rival-party-by-starter`, commit 5f02b6b29, PR 9 merged into dev at 11dc88553):
  - Decided 2026-12-22: the rival uses only the vanilla trainer IDs, one per battle and starter type. Scripts pick the ID with `VAR_STARTER_MON`. `GetTrainerParty` (src/battle_setup.c:563) picks the Kanto, Johto or Hoenn party with `VAR_STARTER_SET`. Old saves do not need to stay compatible.
  - Johto and Hoenn parties are listed in `gRivalPartyVariants` (src/data/rival_parties.h). Each party is separate, so species, levels, moves, held items and party size can all differ by starter. Class, name, picture, trainer items and AI flags come from `gTrainers` and are shared by the three regions.
  - A battle or party missing from the table falls back to the Kanto party.
  - The party is read through `GetTrainerParty` for battle creation (src/battle_main.c:1548), battle transition (src/battle_setup.c:598) and prize money (src/battle_script_commands.c:5338). `GetPartySizeLimit` (src/scrcmd.c:2268) still reads `gTrainers`; it is only for gym leaders.
  - Removed the 24 variant IDs (743-766) and moved Brittany, Nick and Ben to 743-745. `NUM_TRAINERS` is 746 and `MAX_TRAINERS_COUNT` is still 800, so 746-799 (54 IDs) are free. Oak's Lab, Route 22 (early), Cerulean and S.S. Anne scripts are back to the vanilla three-way branch.
  - Verified: all 36 existing rival parties and the other 746 trainers match the previous build. In the emulator, all 9 starters at Cerulean and 5 each at Route 22 (early) and S.S. Anne sent out the right team, as did three new games at Oak's Lab (one per region). Prize money and party size follow the chosen party. Pokémon Tower falls back to the Kanto team.
- Remaining:
  - Playthroughs with new games: passed (2026-12-22 on 234a849e3; details in (local, gitignored) `playtests/2026-12-22-REPORT.md`). On older saves the flags of Brittany, Nick and Ben do not carry over. Totodile: Chikorita's line at Oak's Lab, Route 22 (early), Cerulean and S.S. Anne. Mudkip: Treecko's line at the first three.
  - Parties for Pokémon Tower, Silph, Route 22 (late), Champion and Champion rematch are tracked in BG-5.
- Last updated: 2026-12-22
