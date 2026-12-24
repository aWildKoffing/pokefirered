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
- Status: Needs testing (fixes merged to dev, builds)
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
  - Playtest: reclassified moves (Bite, Shadow Ball, Hyper Beam, etc.), Counter/Mirror Coat against reclassified moves, Thick Fat vs Fire Punch, Fire Punch on a frozen target, Water Spout/Psycho Boost damage, AI choosing Reflect/Light Screen/Counter/Mirror Coat.
  - Move category display split out to PF-16.
- Last updated: 2026-12-22

## [AW-2] Friendship bar on summary screen
- Source: PF-12
- Status: Needs testing
- Context: Friendship bar sprites created beside the EXP bar (`CreateFriendBarObjs`, src/pokemon_summary_screen.c:2346). `UpdateFriendBarObjs` (:4469) maps 0-255 across 6 fill tiles at 43 pts/tile. Max friendship is special-cased to show a full bar (:4492, commit 4e5a1cbbd; verified in code, not seen in play). Commits d64fbd5, 2f29d08 ("Friendship tweaks"), 4e5a1cbbd.
- Remaining:
  - Remove the stale `// ADD:` comment at :2345.
  - Playtest at 0 / mid / 255 friendship and on eggs.
- Last updated: 2026-12-22

## [AW-3] Level-up learnset revision (original 252)
- Source: PF-8
- Status: Needs testing (balance playtest)
- Context: Learnsets revised for the original 252 species (commit 7fe1b1c). Base stats tweaked in the same period (333c6c7).
- Remaining: Balance pass through playtesting. Hoenn species learnsets not yet covered by this pass; decide whether they're in scope. PF-9 (TM learnsets) is still open.
- Last updated: 2026-12-20

## [AW-4] XP on capture (optional setting)
- Source: ad-hoc (interacts with PF-6)
- Status: Needs testing; intro prompt blocked
- Context: `FLAG_SYS_EXP_ON_CATCH` (include/constants/flags.h:1376), mirrored into `expOnCatch` (include/battle.h:537). The capture script awards XP when the setting is on (data/battle_scripts_2.s:79-82). A GBA Kid NPC in Oak's Lab toggles the setting (data/maps/PalletTown_ProfessorOaksLab/scripts.inc:1459-1484). Default is off. Commits on the experience-on-capture branch were merged, then fixed in 80353df.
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
  - Added Yang's first battle on Route 19's beach (11,13), after Koga, as the user asked 2026-12-23: `TRAINER_YANG_ROUTE19` (746, include/constants/opponents.h:757), Challenger class, src/data/trainers.h:7456. Team: Nidoking 42, Lapras 42, Umbreon 43, Scizor 45 (src/data/trainer_parties.h:11341), between Koga's ace (44) and Sabrina's (46). He faces the sea and only battles when talked to.
    - Win or lose, the scene goes on (`RIVAL_BATTLE_HEAL_AFTER`: no whiteout, no money lost, party healed). He gives a Metal Coat, and then talks about a strong Pokémon in the Seafoam Islands (data/maps/Route19/scripts.inc:14).
    - `Route19_OnTransition` (scripts.inc:6) hides him until `FLAG_DEFEATED_KOGA`, and again once `FLAG_GOT_METAL_COAT_FROM_YANG` (include/constants/flags.h:136) is set, so he is gone after the next map load. With a full bag he stays until the player has room.
    - Lowered the Challenger prize rate from 50 to 20 (src/battle_main.c:454) at the user's request 2026-12-23. Yang now pays ¥3,600 (was ¥9,000) and Ben ¥1,200 (was ¥3,000), both checked in battle. Only these two use the class.
    - `StartTrainerBattle` (src/battle_setup.c:931) treated any heal-after battle as Oak's tutorial, so Oak's lines appeared. It now needs the whole tutorial flag.
    - Verified in the emulator with temporary shortcuts, since reverted: not there before Koga; win, loss and full bag; gone after a reload; his colors after the battle; Oak's lab tutorial still works. With a level 42 team of five, the autopilot won one of three battles, all close.
- Remaining:
  - Jer has no trainer yet.
  - Yang says he may go to the Seafoam Islands. No encounter there exists.
  - Canon rival variants for Pokémon Tower, Silph, Route 22 (late), Champion, and Champion rematch are still needed.
  - Trainer-ID capacity is resolved by AW-10: 53 IDs are free (747-799).
- Last updated: 2026-12-23

## [AW-6] Gym challenge rules
- Source: ad-hoc (related to PF-6 level caps)
- Status: Needs testing
- Context: gym leaders + Giovanni and the Elite 4 revised (gym-leaders branch). Rule set, verified in code:
  - Party limit: an official outside the gym refuses a party larger than the leader's own (`GetPartySizeLimit`, src/scrcmd.c:2268). Pewter 2, Cerulean 3, Vermilion 3, Celadon 4, Fuchsia 4, Saffron 4. He stops checking once the leader is beaten. Commits 821caf0, face3e4, fixed in 42d86d0b9, Fuchsia and Saffron added in b657f42bd (see BG-6). Cinnabar and Viridian have no official.
  - One attempt: a blocker on the exit mat keeps the player in until the leader is beaten, in all eight gyms (data/scripts/gym_exit_blocker.inc; d0b09ad, f3122883a, PR 2). Saffron Gym no longer allows Escape Rope or Dig.
  - Reward: two copies of the leader's TM (e514533). Brock TM39, Misty TM03, Lt. Surge TM34, Erika TM19, Koga TM06, Sabrina TM04, Blaine TM38, Giovanni TM26.
  - Weather (2103aab): Pewter sandstorm, Cerulean rain, Celadon shade, Fuchsia fog, Cinnabar `WEATHER_SUNNY` (no effect, see PF-17). None in the others.
- Remaining: Decide whether Cinnabar and Viridian should get an official too (their leaders have 4 and 5 Pokémon). Playtest each gym. Gym weather: the Viridian drought hang (BG-2) is closed with Viridian Gym set to `WEATHER_NONE`, and harsh-sun gyms are PF-17.
- Last updated: 2026-12-22

## [AW-7] Early-game progression & content rebalance
- Source: ad-hoc
- Status: In progress (early game through Cerulean/Celadon)
- Context: All starters added (Johto + Hoenn, dee3286). Encounter tables revised through Pokémon Tower / Power Plant (encounter-tables branch). Wild held items added to rare encounter slots (333c6c7). Early game reworked through Cerulean (0746497), with XP/difficulty curves (cfd51db41, 8b095e5). Mt Moon Rockets/fossils changed (c559f23, 7b7bb21). Mart offerings, Celadon Dept, and Game Corner tweaked (be89eac, 013ca14). Map collision fixes in Viridian Forest, Mt Moon, and others (0da8512, 3c006ca). Wild grass tables: early routes adjusted (c3f27fec3), Routes 12-18 and 21 reworked (519942484, PR 4). BR-4 has the full inventory.
- Remaining: Extend the difficulty curve and rework past Cerulean. Playtest the Mt Moon fossil fix and the level balance of the new Route 12-18 and 21 tables.
- Last updated: 2026-12-22

## [AW-8] QoL batch
- Source: ad-hoc
- Status: Needs testing
- Context: Trade evolutions modified (5bf7cad). CUT trees removed from Kanto (662238d; the last three, in Celadon Gym, in f86f2135a), which de-emphasises HMs and fits the PF-3 Lantern direction. Oak gives 15 Poké Balls at start (211439a). Faster Nurse Joy (e20e6f8 + fix in 80353df). Johto Pokédex enabled at start (123d79e). Default player/rival name choices in the intro (401fa15).
- Remaining: Playtest. Seven CUT trees remain in the Sevii Islands (Two Island, Three Island, Bond Bridge x2, Five Island, Five Isle Meadow x2): decide whether to remove them too. Decide whether the Cut HM/TM keeps any purpose now that Kanto's trees are gone.
- Last updated: 2026-12-22

## [AW-9] Pre-release cleanup (test scaffolding)
- Source: ad-hoc
- Status: Open — must close before any release build
- Context: `{ ITEM_RARE_CANDY, 99 }` in `gNewGamePCItems` (src/player_pc.c:102, `/*TODO remove after testing*/`, commit e8cac55). Untracked `memoryUsageStats.txt` in the repo root.
- Remaining: Remove the Rare Candies (or put them behind a debug build flag). Add `memoryUsageStats.txt` to .gitignore or delete it.
- Last updated: 2026-12-20

## [AW-10] Rival party chosen at runtime (trainer-ID capacity)
- Source: PF-15
- Status: Needs testing
- Context (branch `feat/rival-party-by-starter`, commit 5f02b6b29, PR 9 merged into dev at 11dc88553):
  - Decided 2026-12-22: the rival uses only the vanilla trainer IDs, one per battle and starter type. Scripts pick the ID with `VAR_STARTER_MON`. `GetTrainerParty` (src/battle_setup.c:563) picks the Kanto, Johto or Hoenn party with `VAR_STARTER_SET`. Old saves do not need to stay compatible.
  - Johto and Hoenn parties are listed in `gRivalPartyVariants` (src/data/rival_parties.h). Each party is separate, so species, levels, moves, held items and party size can all differ by starter. Class, name, picture, trainer items and AI flags come from `gTrainers` and are shared by the three regions.
  - A battle or party missing from the table falls back to the Kanto party.
  - The party is read through `GetTrainerParty` for battle creation (src/battle_main.c:1548), battle transition (src/battle_setup.c:598) and prize money (src/battle_script_commands.c:5338). `GetPartySizeLimit` (src/scrcmd.c:2268) still reads `gTrainers`; it is only for gym leaders.
  - Removed the 24 variant IDs (743-766) and moved Brittany, Nick and Ben to 743-745. `NUM_TRAINERS` is 746 and `MAX_TRAINERS_COUNT` is still 800, so 746-799 (54 IDs) are free. Oak's Lab, Route 22 (early), Cerulean and S.S. Anne scripts are back to the vanilla three-way branch.
  - Verified: all 36 existing rival parties and the other 746 trainers match the previous build. In the emulator, all 9 starters at Cerulean and 5 each at Route 22 (early) and S.S. Anne sent out the right team, as did three new games at Oak's Lab (one per region). Prize money and party size follow the chosen party. Pokémon Tower falls back to the Kanto team.
- Remaining:
  - A normal playthrough with a Johto or Hoenn starter. Start a new game: on older saves the flags of Brittany, Nick and Ben do not carry over.
  - Parties for Pokémon Tower, Silph, Route 22 (late), Champion and Champion rematch are tracked in BG-5.
- Last updated: 2026-12-22

## [AW-12] Custom overworld sprites
- Source: ad-hoc (related to SL-1, AW-5)
- Status: In progress
- Context (branch `add-new-sprites`, off dev 234a849e3):
  - Added the Rocket Admin (design approved by the user 2026-12-23), `OBJ_EVENT_GFX_ROCKET_ADMIN` (152, include/constants/event_objects.h:158), art in graphics/object_events/pics/people/rocket_admin.png. It uses the shared `npc_white` palette, and combines the Rocker's head with a recolored Scientist coat.
  - Added Brittany, `OBJ_EVENT_GFX_BRITTANY` (153, include/constants/event_objects.h:159), art in graphics/object_events/pics/people/brittany.png: long red hair with orange highlights and a purple headband, no hat (chosen by the user 2026-12-23 over twin tails and three other styles). It uses the shared `npc_blue` palette; the hair is based on Daisy and the body on Woman_1. She replaces RS May in data/maps/ViridianForest/map.json.
  - Added Nick's map sprite, `OBJ_EVENT_GFX_NICK` (154, include/constants/event_objects.h:160), art in graphics/object_events/pics/people/nick.png: bald, dark brown beard, closed grey coat, hands in his pockets. It uses the shared `npc_white` palette; the head is based on Blaine and the coat on Scientist. He replaces RS Brendan in data/maps/CeruleanCity/map.json. Design approved by the user 2026-12-23.
  - Added the Rocket Admin's battle portrait, `TRAINER_PIC_ROCKET_ADMIN` (148), art in graphics/trainers/front_pics/rocket_admin_front_pic.png: open black coat with a red lining and swept-back blond hair, based on Drake's body and Maxie's head. Added the class `TRAINER_CLASS_ROCKET_ADMIN` (108, "ROCKET ADMIN"), prize money 10 like the Magma and Aqua Admins (src/battle_main.c:469). No trainer uses either yet.
  - Added Brittany's battle portrait, `TRAINER_PIC_BRITTANY` (149), art in graphics/trainers/front_pics/brittany_front_pic.png: skipping while tossing a ball, with a purple headband, based on the RS Cooltrainer (chosen by the user 2026-12-23 over a version with a bow). `TRAINER_BRITTANY_EARLY` uses it (src/data/trainers.h:7429).
  - Added two battle portraits for Nick, `TRAINER_PIC_NICK` (150) and `TRAINER_PIC_NICK_CHAMPION` (151), art in graphics/trainers/front_pics/nick_front_pic.png and nick_champion_front_pic.png: bald, dark brown beard, the same grey coat. Design approved by the user 2026-12-23. In the first the coat is closed and his hands are in his pockets; `TRAINER_NICK_CERULEAN` uses it (src/data/trainers.h:7439). In the second the coat is open with a gold lining and he raises a Premier Ball, his signature ball; it is meant for a later battle at full strength and no trainer uses it yet. Based on Giovanni, Maxie and Blaine.
  - Added Ben's map sprite, `OBJ_EVENT_GFX_BEN` (155, include/constants/event_objects.h:161), art in graphics/object_events/pics/people/ben.png: curly blond hair, red tee, gold chain and blue jeans, to match his Mt. Moon portrait. It uses the shared `npc_blue` palette; the body is based on Rocker. He replaces Youngster in data/maps/MtMoon_B2F/map.json. Design approved by the user 2026-12-23.
  - Added two battle portraits for Ben, `TRAINER_PIC_BEN` (152) and `TRAINER_PIC_BEN_LATE` (153), art in graphics/trainers/front_pics/ben_front_pic.png and ben_late_front_pic.png: short curly blond hair, a small smirk, a gold chain, a fitted tee and baggy jeans. Poses chosen by the user 2026-12-23. In the first he kneels in a red tee, tossing a ball (based on Sidney); `TRAINER_MT_MOON_BEN` uses it (src/data/trainers.h:7449). In the second he stands with his arms crossed and one eyebrow raised, in a charcoal tee (based on Brock, chosen by the user 2026-12-23 over two other cocky poses); it is meant for a later battle and no trainer uses it yet. The Mt. Moon portrait's design was approved by the user 2026-12-23.
  - Added Yang's map sprite, `OBJ_EVENT_GFX_YANG` (156, include/constants/event_objects.h:162), art in graphics/object_events/pics/people/yang.png: bald, brown skin, black moustache, dark green shirt, blue jeans; the head is based on Nick. He has his own palette in `PALSLOT_NPC_SPECIAL` (chosen by the user 2026-12-23), because no shared palette has brown skin, plus a paler one for reflections (src/event_object_movement.c:471, :502, :605, :625). He cannot share a map with the Seagallop, S.S. Anne or Meteorite, which use the same slot. Placed on Route 19 (AW-5). Design approved by the user 2026-12-23.
  - Added a battle portrait for Yang, `TRAINER_PIC_YANG` (154), art in graphics/trainers/front_pics/yang_front_pic.png: bald, brown skin, thin black moustache, dark green long-sleeved shirt, baggy jeans, tossing a ball (based on Giovanni's body and Nick's head). Pose chosen by the user 2026-12-23 over two others, a version with a beanie and two with the ball held in his hand. Design approved by the user 2026-12-23. `TRAINER_YANG_ROUTE19` uses it (AW-5).
  - Steps for adding more sprites, portraits and classes are in docs/adding_overworld_sprites.md.
  - Verified: builds without warnings. In the emulator, all nine frames and the mirrored right-facing ones match the PNG for all five sprites, and dialogue is blue for the Admin, Nick, Ben and Yang, and red for Brittany. Tested with temporary map edits in the Cerulean Pokémon Center, Viridian Forest, Cerulean City and Viridian City, since reverted. Yang's reflection in Viridian's pond has the right colors, and his colors are kept after closing the bag. Brittany's challenge in Viridian Forest was played from being spotted to the end of the battle, by temporarily clearing her trainer flag. The Admin's portrait, title and prize money were checked in a full battle by temporarily giving them to a Cerulean Gym trainer, since reverted. Nick's Cerulean battle was played to the end, and his second portrait was checked in the same battle. Ben's Mt. Moon battle was played to the end, and his second portrait and Yang's were checked there through temporary swaps, since reverted.
- Remaining:
  - The Rocket Admin is not placed on any map and no trainer uses his portrait or class. The user plans to swap him for a grunt in Rocket Hideout and Silph Co. after walking those maps.
  - Later battles for the second portraits of Nick and Ben.
- Last updated: 2026-12-23
