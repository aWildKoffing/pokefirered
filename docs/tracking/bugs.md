# Bug Tracker

Defects found in playtesting or code review. Fixed bugs move to the Closed section with the commit hash.

Format per entry:
```
## [BG-N] Title
- Status: Open / In progress / Needs testing / Closed
- Severity: Low / Med / High
- Repro: numbered steps
- Expected / Actual:
- Suspected cause: (mark verified vs. hypothesis, cite file:line when known)
- Proposed fix:
- Added: YYYY-MM-DD
```

---

## Open

## Closed

## [BG-16] Pallet Town parcel NPC never moves to the town exit if START was opened first
- Status: Closed (2026-12-25, PR 42 merged into dev at 03f05dfc9; fix in 584293116)
- Severity: Med (the parcel shortcut is silently lost; the Viridian Mart delivery still works)
- Repro:
  1. New game. Press START once (or read the Trainer Tips sign in Pallet Town) before taking a starter.
  2. Take a starter, beat the rival and leave Oak's Lab.
- Expected / Actual: She waits at the Route 1 exit and hands over Oak's Parcel. / She stays by the sign and no parcel is offered.
- Suspected cause (verified, reproduced in Hard Mode): vanilla skips her START-menu tutorial for players who already know it, by setting `VAR_MAP_SCENE_PALLET_TOWN_SIGN_LADY = 1`, which also stops `PalletTown_EventScript_SetSignLadyPos` from moving her. Not specific to Hard Mode: no step on this path reads `FLAG_SYS_HARD_MODE`.
- Fix: removed all three places that set the var early: `PalletTown_EventScript_TryReadySignLady` and the Trainer Tips `setvar` (data/maps/PalletTown/scripts.inc), and `ReadyEndSignLadyScene` (data/maps/PalletTown_ProfessorOaksLab/scripts.inc). The var is now set only by the parcel handoff.
  - Tested: new Hard Mode game with START opened and the sign read. She waited at (12,2), and Oak accepted the parcel without a Mart visit.
  - Saves already past the lab with the var set keep the old behavior and use the Mart delivery.
  - Playtest (played, 2026-12-25 on b5e66a4f6; four new Normal Mode games, run folders (local, gitignored) `playtests/2026-12-25-bg16-START-only`, `-sign-only`, `-both` and `-neither`): in all four she waited at (12,2) and gave the parcel once, both when walking into the trigger at (13,2) and when talking to her first (BG-1). Walking through the trigger again, talking to her again and coming back from Route 1 gave no second parcel. Oak took it in all four games. In one game the Viridian Mart was entered with the parcel in the bag and gave no second one.
  - Left: nothing found.
- Added: 2026-12-25

## [BG-5] Rival uses Kanto-starter teams from Pokémon Tower onward when the player chose Johto/Hoenn
- Status: Closed (2026-12-25, PR 40 merged into dev at 8afa1d2ec; fix in e84cfc3cf)
- Severity: Med
- Repro:
  1. New game, JOHTO set, take Cyndaquil. The rival takes Totodile.
  2. Beat the rival at Cerulean and S.S. Anne. His last Pokémon is Totodile, then Croconaw, which is correct.
  3. Fight the rival at Pokémon Tower 2F, then at Silph Co. 7F.
- Expected / Actual: Expected: Croconaw at the Tower and Feraligatr (or Croconaw) at Silph. Actual: **Wartortle L25** at the Tower and **Blastoise L40** at Silph, both observed in run 2.
- Suspected cause:
  - Verified: trainer_parties.h has Johto/Hoenn variants only for OaksLab, Route22Early, Cerulean and SsAnne. PokemonTower, Silph, Route22Late and Champion have only the Squirtle, Bulbasaur and Charmander parties.
  - Verified: these scripts branch only on `VAR_STARTER_MON` and ignore `VAR_STARTER_SET`: data/maps/PokemonTower_2F/scripts.inc:31-33, data/maps/SilphCo_7F/scripts.inc:45-47, data/maps/Route22/scripts.inc:184-186, data/maps/PokemonLeague_ChampionsRoom/scripts.inc:104-106 (first battle) and :110-112 (rematch).
- Tracking: this is the open "Remaining" item in AW-5. No longer blocked: AW-10 (commit 5f02b6b29) added the runtime party lookup, so no new trainer IDs or script branches are needed.
- Seen again 2026-12-24 on bbd349437, at the Tower: Torchic player, Wartortle L33; Treecko and Chikorita players, Charmeleon L33; Mudkip player, Venusaur L33.
- Proposed fix: add Totodile/Chikorita/Cyndaquil/Mudkip/Treecko/Torchic parties for Tower, Silph, Route 22 (late) and Champion (first fight and rematch) to trainer_parties.h, and one entry per battle and starter type to `gRivalPartyVariants` (src/data/rival_parties.h). The BG-4 evolution fix is merged, so nothing blocks this.
- Fix (e84cfc3cf, branch `fix/bg5-rival-late-parties`): added 30 parties to src/data/trainer_parties.h (from :5643, `sParty_RivalPokemonTowerTotodile`, to :11513, `sParty_ChampionRematchTorchic`) and 15 entries to `gRivalPartyVariants` (src/data/rival_parties.h:66-140).
  - Each party copies the Kanto one (levels, IVs, items, other Pokémon) and changes only the starter. Kanto parties are unchanged.
  - Starter stages follow the evolution levels. The Tower starter is now L33, so it is Feraligatr or Meganium (evolve at 30 and 32), not Croconaw as expected above; the other four are middle stages. All are final stages from Silph on, where the ace is L43 since 05567b202.
  - The user approved the 18 movesets for Route 22 (late), Champion and rematch on 2026-12-24. All moves are legal by level-up, TM or tutor.
  - Verified in the emulator on e84cfc3cf: all 45 battles (5 battles, 9 rival starters) load the species, levels and moves in the source. They were started from their battle scripts on a badge 5 save with the starter variables set, not reached in play.
  - Verified in play, on the same parties before the branch was moved to the current dev: a Mudkip save beat the rival at the Tower through the normal trigger. He used Grovyle L33, and the prize money and the scene after the battle worked.
  - Playtest (played, 2026-12-25 on b5e66a4f6, run folder (local, gitignored) `playtests/2026-12-25-bg5-silph`, from `silph-rival.sav`): a Totodile player reached the Silph Co. 7F rival through the normal trigger. He used Pidgeot 40, Gyarados 41, Growlithe 38, Alakazam 38 and Meganium 43, and left as usual after the battle.
  - Playtest (played, 2026-12-25 on b5e66a4f6, run folders (local, gitignored) `playtests/2026-12-25-c2-A-totodile` and `-c2-B-torchic-late`, from the two `shop-8-badges.sav`): reached through the normal triggers, the Route 22 rival had Meganium 53 (Totodile player) and Swampert 53 (Torchic player), and the Champion Meganium 63 and Swampert 63. Screenshots checked. Difficulty is under AW-5.
  - Playtest (played, 2026-12-25 on b5e66a4f6, run folder (local, gitignored) `playtests/2026-12-25-c5-normal-treecko`): a Treecko player met Torchic L18 in Cerulean, Combusken L24 on the S.S. Anne and Combusken L33 at the Tower, all through the normal triggers. Screenshot checked.
  - Not tested in play: the Champion rematch, and the late battles of the other three starters (verified by script above).
- Added: 2026-12-22

## [BG-11] Pokédex rewards broken since KANTO_DEX_COUNT became 251 (Oak's rating, diploma, Trainer Card star)
- Status: Closed (2026-12-25, PR 32 merged into dev at fd9f8bbb9; fix in cdaaa479f and e3c1582f1)
- Severity: Low
- Repro (from code, not observed in play):
  1. Catch between 150 and 249 species with national numbers up to 251.
  2. Ask Prof. Oak to rate the Pokédex.
- Expected / Actual: Expected: a rating that matches the count. Actual: the "fewer than 10" text.
- Suspected cause:
  - Verified in code: commit 123d79ec1 set `KANTO_DEX_COUNT` to `NATIONAL_DEX_CELEBI` (include/constants/pokedex.h:425). `GetProfOaksRatingMessageByCount` (src/prof_pc.c) has tiers only up to 150, then checks for exactly 250 or 251. Everything between falls through to `PokedexRating_Text_LessThan10` (src/prof_pc.c:103).
  - Verified in code: at exactly 250 it still exempts only Mew.
  - Verified in code: `HasAllKantoMons` (src/pokedex.c:110) now needs numbers 1-250, including Mew, Lugia and Ho-Oh. It gates the Celadon diploma (data/maps/CeladonCity_Condominiums_3F/scripts.inc:19) and a Trainer Card star (src/trainer_card.c:850).
- Decision (2026-12-24): Oak's rating, his aides, the National Dex unlock and the spare Poké Balls check all count every species (national numbers 1-386), not only the first 151 or 251.
- Fix:
  - data/scripts/pokedex_rating.inc:39: Oak shows and rates the national count, with or without the National Dex. His second "NATIONAL POKéDEX" count showed the same numbers, so it is removed.
  - src/prof_pc.c:91-116: seven new tiers, below 160, 180, 200, 225, 250, 275 and 300, with new texts in data/text/pokedex_rating.inc. The "nothing left to say" text moves from 140 to 300 (78% of 386). "Entirely complete" needs `HasAllMons` (everything except Mew, Lugia, Ho-Oh, Celebi, Jirachi and Deoxys).
  - src/pokedex.c:110: `HasAllKantoMons` (diploma, Trainer Card star) still covers 1-251 but now exempts Mew, Lugia, Ho-Oh and Celebi. `HasAllMons` reuses it and behaves as before.
  - `VAR_0x8004` = 1 (national count) for every other `GetPokedexCount` caller: the National Dex unlock (data/maps/PalletTown/scripts.inc:52; the lab reuses the rating's count), the spare Poké Balls check (data/maps/PalletTown_ProfessorOaksLab/scripts.inc:869) and the five aides (Route2_EastBuilding:13, Route10_PokemonCenter_1F:39, Route11_EastEntrance_2F:63, Route15_WestEntrance_2F:29, Route16_NorthEntrance_2F:29). Before, a Hoenn starter alone counted as 0, so Oak never gave those players the spare balls.
- Verified in the emulator with caught flags set in memory:
  - Oak's PC, old build (d8dc6a4f9) and fix: 150, 200 and 380 caught gave the "lots to do" text before and the right text after. 49 plus 5 Hoenn species is now rated as 54.
  - Rating tiers: the first and last count of every tier from 140 to 380, with Hoenn species included; the new texts fit the message box.
  - Oak's lab: rating and completion scene. National Dex unlock from Pallet Town and from the lab, played to the end at 55 plus 10 Hoenn species; refused in Pallet Town at 49 plus 10.
  - Spare Poké Balls: given with only a Hoenn starter caught; normal rating with two species.
  - All five aides: item given at exactly the required count with 3 Hoenn species included, refused at one fewer.
  - Diploma and Trainer Card star: given at 247 (all but the four exempt), refused with one other species missing.
- Playtest (played, 2026-12-25 on b5e66a4f6, run folder (local, gitignored) `playtests/2026-12-25-c5-normal-treecko`), with naturally caught species, two of them Hoenn (Treecko, Grovyle):
  - The Route 2 aide (10 species) gave HM05. The Route 10 aide gave the Everstone at exactly 20, and the Route 11 aide the Itemfinder at exactly 30. Without the Hoenn species both would have been two short.
  - Prof. Oak in his lab: "118 seen and 30 owned", with the rating text for 30.
  - Seen on the way, by design: the Pokédex screen itself says 18 and 28 owned at those points, because it hides Hoenn species until the National Dex (BG-4). A player can see two different numbers.
  - Not tested in play: the aides at 40 and 50, the National Dex unlock, the diploma, the tiers above 30.
- Added: 2026-12-22

## [BG-7] Fuchsia Mart sells Safari Balls for ₽0
- Status: Closed (2026-12-24, PR 30 merged into dev at 051a392d0; fix in 44fc80586)
- Severity: Low
- Repro:
  1. Go to the Fuchsia City Mart.
  2. Talk to the clerk and choose BUY.
- Expected / Actual: Expected: Safari Ball with a non-zero price, or not stocked. Actual: the list shows "SAFARI BALL 0". I didn't buy any; whether they work at 1.5x outside the Safari Zone is a hypothesis.
- Suspected cause:
  - Verified: data/maps/FuchsiaCity_Mart/scripts.inc:28 adds `ITEM_SAFARI_BALL`. This came in with be89eac6b "Tweak Mart offerings".
  - Verified: src/data/items.json:86 gives Safari Ball `"price": 0`, the vanilla value, because it was never meant to be sold.
- Proposed fix: set a price, for example on par with Net Ball at 1000, or remove it from the Mart list if it was added by mistake. If kept, decide how it should behave outside the Safari Zone.
- Fix: Safari Balls removed from the Fuchsia Mart list (user decision, 2026-12-24). Verified: no Mart in the built ROM sells an item priced 0.
- Added: 2026-12-22

## [BG-15] Celadon Game Corner prize menus don't match the prizes
- Status: Closed (2026-12-24, PR 28 merged into dev at e9876bb48; fix in 83a70bb68)
- Severity: Med
- Repro:
  1. Get the Coin Case and at least 1200 coins, and go to the Game Corner prize room.
  2. At the middle counter, pick "SCYTHER 5,500 COINS" and answer YES.
- Expected / Actual: Expected: a Scyther at the listed price. Actual: a Pinsir for 1200. Before the fix:
  - Pokémon: Dratini offered Eevee, Scyther gave Pinsir, Porygon offered Scyther, and NO THANKS offered Heracross. Dratini, Larvitar, Tauros, Kangaskhan, Skarmory and Porygon could not be bought.
  - Items: Yellow Flute offered Magnet, and NO THANKS offered Yellow Flute.
  - TMs: prices were the old ones, TM02 was missing, and NO THANKS left the text and coin boxes on screen while the player could walk.
- Suspected cause: verified: 013ca1453 changed the prizes and prices only in data/maps/CeladonCity_GameCorner_PrizeRoom/scripts.inc. The menu rows and prices in src/script_menu.c and src/strings.c stayed vanilla, and the script only receives the row number. TM02 also reused `case 4`.
- Fix:
  - The three counters use the scrolling `ListMenu` special (`LISTMENU_GAME_CORNER_*` in include/constants/menu.h, rows in `sListMenuLabels`, src/field_specials.c), because 13 rows don't fit in a multichoice. The old multichoice lists and strings are removed.
  - Menu text now has the prizes and prices of 013ca1453: 12 Pokémon, 6 TMs, 6 items. The prices charged are unchanged.
  - tools/playtest/playtest.py stops at this kind of menu instead of pressing A.
  - Verified in the emulator: every row bought once, with the right prize and price; NO THANKS and B on each counter; answering NO (items); too few coins (Pokémon and TMs).
  - Not tested: buying with a full party (goes to the PC) or a full bag, and the other menus that share `ListMenu` (Silph Co. elevator, berry powder, badge list), whose settings are unchanged.
- Added: 2026-12-24

## [BG-8] Game reset to the intro in the middle of a trainer battle (not reproduced)
- Status: Closed (2026-12-24; playtest tool fault, not a game bug; tool fixed in 852ccbf4d)
- Severity: High (if real)
- Repro (only seen once):
  1. Load (local, gitignored) `playtests/2026-12-22-run3-squirtle/saves/cerulean.sav`. This is the run 3 save just before the Cerulean rival, though from the replay rather than the crashing attempt.
  2. Walk north to trigger the rival. Team: Wartortle L23, Aipom L20, Machop L9.
  3. In the crashing attempt, Aipom led and used Scratch against the rival's Pidgeotto L17 for about 4 turns.
- Expected / Actual: Expected: the battle continues. Actual: the game returned to the GAME FREAK intro (`CB2_Intro`), with `gBattleOutcome` 0 and the party data in RAM from before. The same matchup on the replay did not crash.
- Suspected cause: hypothesis only.
  - It may share a root cause with BG-9 (enemy party data corruption after the AI uses an item).
  - It could also be an emulator/harness artifact.
  - The battle-related dev changes I reviewed (move split, Thick Fat, Aipom Stick/Thick Club, expOnCatch fields added at the end of `BattleScripting`) don't show an obvious fault.
- Proposed fix: replay the battle several times from the save with mGBA logging on, using the new `pt_pc` probe in tools/playtest/shim.c. Save a state every turn so the frame before the reset can be inspected. Close the ticket if it doesn't reproduce after about 10 tries.
- Added: 2026-12-22
- Repro attempts: not reproduced in 10 of 10 replays from the save, with varied timing, 7-10 Aipom turns each and a state saved every turn (2026-12-22 on 234a849e3; details in (local, gitignored) `playtests/2026-12-22-REPORT.md`). Decided 2026-12-22: keep open for at least one more round of testing before closing, even though this round reached the "about 10 tries" above.
- Root cause of the 2026-12-23 repro (verified): the playtest tool. Right after a reset mGBA restores a THUMB savestate one instruction too early, so one instruction runs twice at the start of a tool call. Against Misty in Hard Mode the state had been saved inside `GetSubstruct` (src/pokemon.c), just before its jump table, so the game jumped to a garbage address and reset. It happened every time from that state, and never with the state loaded twice (tools/playtest/shim.c, `pt_load_state`, 852ccbf4d). That the first sighting had the same cause is a hypothesis: that state no longer exists. States and steps: (local, gitignored) `playtests/2026-12-23-bg8-bg9-repro/`.
- Independent check, 2026-12-23 (verified for the saved Misty battle, on the ROM of 852ccbf4d):
  - All steps of the repro README gave the expected results. With the old loader the state resets even with no buttons pressed.
  - Cause, both directions: loading exactly and then repeating one instruction by hand brings the reset back; the old load with its program counter corrected by 2 bytes does not reset.
  - More precise than the root cause above: a single load is wrong only when the CPU is in ARM mode and the saved THUMB program counter is not a multiple of 4 (791 of 791 such loads were 2 bytes early, 2026 of 2026 others exact).
  - Compared with runs that were never reloaded, the fixed loader matched exactly at 216 of 216 points; the old one differed at 40 of 216.
  - No reset or Bad EGG in 96 battles from the two saved states with the fixed loader, with varied timing and moves (many played out alike).
  - Limits: only mGBA 0.8.4 was used, and the first sighting was not tested.
- Six full playthroughs with the fixed loader, 2026-12-24 on bbd349437: no reset in about 3,700 battles.
- Closed 2026-12-24 (user decision) as a playtest tool issue. No game code changed. The first sighting was never tied to the tool fault directly; see Limits above.
- Last updated: 2026-12-24

## [BG-9] Foe name shows as "Bad EGG" after a trainer uses a healing item (not reproduced)
- Status: Closed (2026-12-24; playtest tool fault, not a game bug; tool fixed in 852ccbf4d)
- Severity: Med
- Repro (only seen once):
  1. Load (local, gitignored) `playtests/2026-12-21-run1-bulbasaur/saves/before-Surge.sav`.
  2. Fight Lt. Surge with Nidoqueen leading.
  3. Wait for Surge to use a Super Potion on Flaaffy while it's at low HP and not yet poisoned.
- Expected / Actual: Expected: "Foe FLAAFFY used TACKLE!". Actual: every later message read "Foe Bad EGG …", for example "NIDOQUEEN's POISON POINT poisoned Foe Bad EGG!". The HP box still said FLAAFFY. A replay where Surge used Super Potion and then Full Heal on a poisoned Flaaffy didn't show it, and Erika's, Koga's and Sabrina's Hyper Potions never showed it either.
- Suspected cause: hypothesis. Battle message names come from `GetMonData(…, MON_DATA_NICKNAME)` on gEnemyParty. "Bad EGG" means that mon's box checksum failed, so something wrote to gEnemyParty[n] without recomputing the checksum around the AI item use. No dev change I reviewed touches that path, so this may be a vanilla timing issue made visible by the new AI items.
- Proposed fix: reproduce first, then add a debug check of the enemy mon's checksum after the AI's item use (`HandleAction_UseItem` / opponent `SetMonData`).
- Added: 2026-12-22
- Repro attempts: not reproduced in 26 battles from the save. In 14 of them Surge healed a Flaaffy that was not poisoned, and the next 4-15 turns were watched (2026-12-22 on 234a849e3; details in (local, gitignored) `playtests/2026-12-22-REPORT.md`). No enemy mon had its Bad EGG flag set.
- Lead, hypothesis: `GetMonData` / `SetMonData` decrypt the party data in place, so a read from an interrupt at that moment would fail the checksum. No such read was found in `VBlankCB_Battle`; other interrupt handlers were not checked.
- Root cause of the 2026-12-23 repro (verified): the same playtest tool fault as BG-8. Against Misty, Bellsprout became "Bad EGG" and went from L19 to L27, because its stored checksum no longer matched its data. It happened every time from that state; with the fixed tool (852ccbf4d) the same commands gave a normal win and L20. That the first sighting had the same cause is a hypothesis. States and steps: (local, gitignored) `playtests/2026-12-23-bg8-bg9-repro/`.
- Independent check, 2026-12-23 (verified for the saved Misty battle, on the ROM of 852ccbf4d; the general results are under BG-8):
  - The saved state is healthy: every party checksum is valid. The damage starts after the load.
  - Path: the state was saved in `GetMonData3` -> `GetBoxMonData3` -> `CalculateBoxMonChecksum` -> `GetSubstruct` -> `__umodsi3`. The repeated shift makes `personality % 24` return 93404522 instead of 2, so the checksum is computed from the wrong data and no longer matches.
  - Repeating that one instruction by hand after an exact load gives the same Bad EGG; correcting the old load by 2 bytes gives the normal win.
  - Limits: the first sighting (Lt. Surge's Flaaffy) was not tested.
- Six full playthroughs with the fixed loader, 2026-12-24 on bbd349437: no "Bad EGG" in the logs of about 3,700 battles, 12 of them against Lt. Surge.
- Closed 2026-12-24 (user decision) as a playtest tool issue. No game code changed. The first sighting was never tied to the tool fault directly; see Limits above.
- Last updated: 2026-12-24

## [BG-14] Koga's last Weezing uses Explosion against the player's last Pokémon, a draw that counts as a loss
- Status: Closed (2026-12-24; works as intended, no code change)
- Severity: Low
- Repro:
  1. Load (local, gitignored) `playtests/2026-12-24-normal-2-chikorita/saves/before-Koga.sav`.
  2. Beat Koga's first three Pokémon and reach Weezing with one Pokémon left.
  3. Bring Weezing to half its HP or less without beating it. It may use Explosion; both faint, and the player whites out.
- Expected / Actual: First reported as a forced draw, which was wrong. As Koga's last Pokémon, Weezing uses Explosion only if the player is also on the last Pokémon and Weezing is at 50% HP or less. It drew 4 times in 18 battles with Koga on 2026-12-24, with Weezing at 8, 29, 43 and 47% HP. My teams were worn out or short a member each time.
- Cause (verified in code, vanilla rules):
  - `AI_CBM_Explosion` (data/battle_ai_scripts.s:224): on the AI's last Pokémon the move scores -10 if the player has others, so it is never chosen, and -1 if not.
  - `AI_CV_SelfKO` (data/battle_ai_scripts.s:802) can only make up for that -1 at 50% HP or less, and more so at 30% or less.
  - Chance per turn in a simulation of the script: none above 50% HP, about 20% at 31-50%, about 60% at 30% or less. Lower if the player is badly poisoned by Toxic, and none if Sludge would knock the player out.
- Decided 2026-12-24: keep it. It only punishes a player who is down to the last Pokémon. All 17 wins against Koga in the playtests so far had at least two Pokémon left.
- Added: 2026-12-24

## [BG-12] Nick in Cerulean can be battled without limit
- Status: Closed (2026-12-24; fix in c9e6f5295)
- Severity: Med
- Repro:
  1. Load (local, gitignored) `playtests/2026-12-22-run4-totodile/saves/nick-returned.sav`. Nick has already been beaten and is back.
  2. Talk to Nick at 39,11 and win the battle.
  3. Leave Cerulean, come back, and repeat.
- Expected / Actual: Expected: Nick is gone after losing, like Ben in Mt. Moon. Actual: he disappears, but returns when the map is reloaded. Each win pays ₽1200 and gave Croconaw L29 441 EXP. Screenshot: `playtests/2026-12-22-run4-totodile/screenshots/30-nick-returned.png`.
- Suspected cause:
  - Verified in code: his object has `"flag": "0"` (data/maps/CeruleanCity/map.json:199), so `removeobject` in `CeruleanCity_EventScript_Nick` (data/maps/CeruleanCity/scripts.inc:360) has no flag to set and lasts only until the map reloads.
  - Verified in code: his script never checks whether he was beaten. `trainerbattle_earlyrival` (scripts.inc:369) goes straight to `EventScript_DoNoIntroTrainerBattle` (src/battle_setup.c:854), which does not check the trainer flag.
  - Verified in play: beaten again from the save above.
- Fix (commit c9e6f5295, branch `fix/bg12-nick-single-battle`). No new saved flag, so existing saves where he was beaten are fixed too. The gifts added later the same day (AW-5) changed when he is hidden and what he says; this describes the original fix:
  - `CeruleanCity_OnTransition` hides him with `FLAG_TEMP_12` once his trainer flag is set (data/maps/CeruleanCity/scripts.inc:8, map.json:199).
  - He uses `RIVAL_BATTLE_HEAL_AFTER` like Yang (scripts.inc:375): losing heals the party, costs no money and still sets his trainer flag, so he is battled once, win or lose.
  - After the battle he says the last line of his old in-battle text on the map, then leaves with the engine's unused `FLDEFF_NPCFLY_OUT` bird (scripts.inc:380). He gives no gift.
  - Verified in the emulator: win and loss (party forced to 1 HP), talking to him from below and from the left; gone after saving and continuing, after re-entering from the Pokémon Center, and from Route 4 (win only); gone from `nick-returned.sav` after one map change.
  - Known limit, from reading the code: a save made in Cerulean before this fix shows him until the first map change.
- Added: 2026-12-22

## [BG-13] Friendship bar on the summary screen is labelled "EXP"
- Status: Closed (2026-12-23; fix in 2c9cbcf19)
- Severity: Low (cosmetic)
- Repro:
  1. Open a Pokémon's summary and go to the Skills page.
  2. Look at the bar under its picture.
- Expected / Actual: Expected: a bar that reads as friendship. Actual: it has the same "EXP" label and colours as the real EXP bar on the same page, so it looks like a second EXP bar. Screenshot (local, gitignored): `playtests/2026-12-22-partC/friend-128-p2.png`.
- Suspected cause: verified in code: `CreateFriendBarObjs` (src/pokemon_summary_screen.c:4415) loads `gSummaryScreen_ExpBar_Gfx`, which includes the "EXP" cap tiles.
- Fix (commit 2c9cbcf19, branch `fix/bg13-friendship-bar-label`):
  - The bar has its own tiles and palette (graphics/summary_screen/friend_bar.png), with a heart in place of "EXP" and a pink fill. No extra VRAM or palette slot: the bar already had its own tags.
  - It moved from under the picture to below the EXP bar, at the same width, and slides with it (user decision, 2026-12-23). The sprite window (`REG_OFFSET_WIN1V`, src/pokemon_summary_screen.c:2405) is 8 lines taller, because it clipped sprites below the EXP bar.
  - It appears on the Skills page only (user decision, 2026-12-23). It used to stay visible on the Moves page after closing the move details.
  - `UpdateFriendBarObjs` (src/pokemon_summary_screen.c:4479) maps 0-255 across 8 fill tiles, 4 points per pixel.
  - Verified in play: fill at 0, 32, 64, 100, 128, 192, 254 (one pixel short) and 255 (full); page flips in both directions, move details, switching Pokémon, and no bar on an egg. Screenshots (local, gitignored): `playtests/2026-12-23-bg13-friend-bar/`.
  - Verified in play, other ways into the summary: from the PC (boxed and party Pokémon), the bar shows each Pokémon's own value, on the Skills page only. Choosing a move to replace (TM, level-up in battle, evolution, move tutor) or to delete (move deleter) shows no bar, and the normal summary is correct afterwards. Not tested: the summary on the trade screen, which needs two linked games.
  - Also closes AW-2 (friendship bar on the summary screen, from PF-12; commits d64fbd5, 2f29d08 and 4e5a1cbbd), whose entry is removed.
- Added: 2026-12-22

## [BG-6] Gym gatekeeper party limit never triggers at Vermilion and Celadon (and likely Cerulean)
- Status: Closed (2026-12-22, PR 8 merged into dev at b7115f4e4; fix in 42d86d0b9, f86f2135a and b657f42bd)
- Severity: Med
- Repro:
  1. Get HM01 from the S.S. Anne captain (this advances `VAR_MAP_SCENE_VERMILION_CITY`). It is not required to reach the Vermilion gym; see the correction below.
  2. Walk to the Vermilion Gym door with 4 or more Pokémon in the party.
  3. Same for Celadon (limit 4) with 5 or more Pokémon.
- Expected / Actual: Expected: the gatekeeper stops you and asks you to deposit down to 3 (Vermilion) or 4 (Celadon). Actual: you walk straight in. This was observed at Vermilion in run 2 with 4 Pokémon. After that I kept to the limits voluntarily.
- Suspected cause:
  - Verified: the Vermilion trigger (data/maps/VermilionCity/map.json, coord event at 14,26) fires only when `VAR_MAP_SCENE_VERMILION_CITY == 0`. data/maps/SSAnne_CaptainsOffice/scripts.inc:21 sets that var to 1, then SSAnne_Exterior/scripts.inc:26 sets it to 2 and VermilionCity/scripts.inc:14 sets it to 3. So the trigger works only until the Captain's scene, and never after it.
  - Verified: the Celadon trigger (data/maps/CeladonCity/map.json, coord event at 11,31) also keys on `VAR_MAP_SCENE_VERMILION_CITY == 0`, which looks like a copy-paste. By Celadon the var is 3.
  - Verified in code, not observed in play: the Cerulean trigger (CeruleanCity/map.json, 31,22) keys on `VAR_MAP_SCENE_CERULEAN_CITY_RIVAL == 0`, and CeruleanCity/scripts.inc:56 sets that var to 1 after the rival battle. That battle normally comes before Misty. My parties were at 3 or fewer there, so I couldn't see it happen.
  - Pewter's trigger, on `VAR_MAP_SCENE_PEWTER_CITY`, worked in run 2.
  - Correction, verified: Cut is not needed to reach Lt. Surge. Commit 662238d4b removed Vermilion's only Cut tree (19,24). On a save from before the S.S. Anne, with no Cut in the party, the player walked to the gym and the gatekeeper worked. Surge before the S.S. Anne is intended (user decision, 2026-12-22).
  - Verified in code: the Vermilion and Cerulean triggers also never check the leader, so beating Surge before the S.S. Anne, or Misty before the rival, leaves the gatekeeper stopping you after the win.
  - Related: AW-6 (gym challenge rules; League Officials added in face3e4).
- Fix (commit 42d86d0b9, branch `bug/gym-gatekeeper-party-limit`, PR 8 merged into dev at b7115f4e4): all four triggers now use `VAR_TEMP_2 == 0`, as the gym exit blockers do, and each `*_EventScript_GymEntrance` starts with `goto_if_set FLAG_DEFEATED_<LEADER>, EventScript_ReleaseEnd`. No new save data.
  - Related fix (commit f86f2135a): removed the three remaining Cut trees in Celadon Gym. They walled off Erika while the exit blocker kept the player inside, so entering without Cut trapped the player.
  - Verified in play: after beating each leader, all four gatekeepers let the player back in without stopping them. With the leader unbeaten, Vermilion refused a party of 4 and admitted 3, and Cerulean admitted 3. Erika can be reached without Cut on a fresh entry.
  - Verified with a temporary build without the flag check, on saves with the story vars already advanced: all four gatekeepers fired.
  - Extension (commit b657f42bd): added the missing officials at Fuchsia (Koga) and Saffron (Sabrina), limit 4 each, with the same trigger and flag check. Saffron's official uses `FLAG_HIDE_SAFFRON_CIVILIANS`, so he appears once Silph Co. is cleared and the Rocket grunt leaves the gym door.
    - Verified in play: both refuse 5, admit 4, and let a party of 5 back in after the leader is beaten. The unbeaten Saffron cases used a temporary build with that gym's exit blocker disabled, to walk out of a save made inside.
  - Verified in one normal playthrough, all six gyms (2026-12-22 on 234a849e3; details in (local, gitignored) `playtests/2026-12-22-REPORT.md`): Pewter refused 4 and admitted 2; Cerulean refused 4 and admitted 3; Vermilion (after HM01) refused 5 and admitted 3; Celadon, Fuchsia and Saffron refused 5 and admitted 4. After each win a party over the limit walked in.
- Added: 2026-12-22

## [BG-4] Johto/Hoenn evolutions are always cancelled before the National Dex (incl. Johto/Hoenn starters)
- Status: Closed (2026-12-22, PR 7 merged into dev at 251c7c03c; fix in c12f89c1d)
- Severity: High
- Repro:
  1. New game. At Oak's lab, pick JOHTO and take Cyndaquil (or any Johto or Hoenn starter).
  2. Level it past 14.
  3. Alternatively, level any wild Johto Pokémon past its evolution level: Sentret, Hoppip, Mareep, Marill, Spinarak, Ledyba, Golbat → Crobat, and so on.
- Expected / Actual: Expected: Cyndaquil evolves into Quilava at 14. Actual: it never evolves. In run 2 it stayed Cyndaquil to L45, which crippled the starter for the whole run.
- Suspected cause:
  - Verified: src/evolution_scene.c:641 forces `EVOSTATE_CANCEL` whenever `!IsNationalPokedexEnabled() && tPostEvoSpecies > SPECIES_MEW`. The same check is at src/evolution_scene.c:1099 for the trade scene.
  - Verified: about 34 evolutions available in the current wild pool hit this check, e.g. Chikorita, Cyndaquil, Totodile, Sentret, Hoppip/Skiploom, Mareep/Flaaffy, Marill, Golbat→Crobat, Eevee→Espeon/Umbreon (now stone evolutions), Onix→Steelix, Scyther→Scizor, Slowpoke→Slowking, Poliwhirl→Politoed.
  - Related, hypothesis, not tested: `SpeciesToPokedexNum` (src/pokemon.c:5878) returns 0xFFFF for species above `KANTO_SPECIES_END` without the National Dex. Hoenn starters and their evolutions may not register in the Pokédex. src/pokemon.c:5166 has the same kind of gate on trade-item evolutions.
- Proposed fix:
  - Remove the auto-cancel blocks at evolution_scene.c:641 and :1099, or replace `> SPECIES_MEW` with a check against the dex that is actually enabled. Commit 123d79ec1 already widened `KANTO_DEX_COUNT` to Celebi.
  - Because Hoenn starters are offered, gating on Johto alone still leaves Treecko, Torchic and Mudkip broken. Removing the block is the simplest fix.
  - Review pokemon.c:5166 and :5878 at the same time.
- Fix (commit c12f89c1d, branch `bug/national-dex-evolutions-broken`, PR 7 merged into dev at 251c7c03c): evolutions no longer check the National Dex. The National Dex itself still unlocks after the League; enabling it from the start was rejected because it blocks the first Elite Four visit (data/maps/IndigoPlateau_PokemonCenter_1F/scripts.inc:8) and opens the Sevii post-game early.
  - src/evolution_scene.c: removed the auto-cancel blocks from `Task_EvolutionScene` and `Task_TradeEvolutionScene`.
  - src/party_menu.c: removed `MonCanEvolve`. It let Johto stone evolutions through to the scene, which cancelled them after the stone was spent.
  - src/pokemon.c:5874: `SpeciesToPokedexNum` always returns the national number, so the summary screen and Hall of Fame no longer show "???" above 151.
  - Verified, same inputs before and after the fix, without the National Dex: Rare Candy on Cyndaquil L38 (existing run 2 save) and Treecko L17 gave no evolution before, Quilava and Grovyle after. Moon Stone on Eevee was spent with no evolution before, Umbreon after. Cyndaquil's summary number was "???" before, 155 after.
  - Verified in code: seen/caught flags were never gated, so the "may not register" hypothesis above is wrong. Hoenn species stay hidden in the Pokédex list until the National Dex; accepted for now.
  - Verified in play after normal battles (2026-12-22 on 234a849e3; details in (local, gitignored) `playtests/2026-12-22-REPORT.md`): Totodile at 18 and 30, Mudkip at 16, wild-caught Sentret at 15, wild-caught Mareep at 15 and 30. Summary numbers 159, 160, 162, 180 and 259 show correctly.
  - Not tested: the trade scene and the Hall of Fame screen. No evolution uses a trade method since 5bf7cadf8, so the trade scene and the check at src/pokemon.c:5166 (left as is) are unreachable.
- Added: 2026-12-22
- Last updated: 2026-12-22

## [BG-3] Game hard-freezes on Unown encounters in Pokémon Tower 3F–6F
- Status: Closed (2026-12-22, PR 6 merged into dev at 277529dca; fix in c9a6a5cab)
- Severity: High
- Repro:
  1. Load (local, gitignored) `playtests/2026-12-22-run2-cyndaquil/saves/tower2f.sav` (any save that can reach the Tower works).
  2. Walk to Pokémon Tower 3F, 4F, 5F or 6F without a Repel.
  3. Walk in the encounter area until a wild battle should start. Unown is in slot 6 (all four floors) and slot 10 (4F–6F), about 6% of encounters.
- Expected / Actual: Expected: a wild Unown battle starts. Actual: the screen freezes with the map-name popup still up. Start does nothing, and input is no longer read. In one case the game later reset to the copyright screen. It happened three times across runs 2 and 3.
- Suspected cause:
  - Verified: `GenerateWildMon` (src/wild_encounter.c:226) handles Unown by computing `chamber = mapNum - MAP_NUM(MAP_SEVEN_ISLAND_TANOBY_RUINS_MONEAN_CHAMBER)` (line 237) and indexing `sUnownLetterSlots[chamber][slot]` (line 238). Outside the Tanoby chambers that index is out of bounds. The value read can be a letter Unown can never have, so the `do/while` in `GenerateUnownPersonalityByLetter` (line 243) never ends.
  - Verified: sampling the program counter of the frozen game showed the CPU spinning in `GenerateUnownPersonalityByLetter`, `GetUnownLetterByPersonalityLoByte` and `Random`.
  - Verified: Unown was added to `sPokemonTower3F–6F_FireRed` in src/data/wild_encounters.json by commit ec1051960 ("Revise Pokemon Tower and Power Plant").
- Proposed fix:
  - Data: remove Unown from the Tower tables, or move it to the Tanoby chambers.
  - Code guard, so a future table edit can't reintroduce it: in `GenerateWildMon`, only use `sUnownLetterSlots` when the player is in a Tanoby chamber. Otherwise use `CreateMonWithNature`, or `GenerateUnownPersonalityByLetter(Random() % NUM_UNOWN_FORMS)`. Bounds-check `chamber` either way.
  - Optional: have the encounter-table tooling (encounter-page.py) flag Unown outside Tanoby.
- Fix (commit c9a6a5cab, branch `bug/unown-crash-encounter`, PR 6 merged into dev at 277529dca): Unown stays in the Tower. New `ChooseUnownLetter` (src/wild_encounter.c:243) uses `sUnownLetterSlots` only inside the seven Tanoby chambers (map group and number both checked) and returns `Random() % NUM_UNOWN_FORMS` everywhere else. Encounter tables unchanged.
  - Verified, in temporary builds with every Tower 4F slot set to Unown: the old code froze in 2 of 4 encounters; the fixed code started 25 of 25 battles.
  - Verified, with a temporary self-test: all 7 chambers x 12 slots still give their table letter, and all 28 letters appear in the Tower.
  - Verified in play with no Repel (2026-12-22 on 234a849e3; details in (local, gitignored) `playtests/2026-12-22-REPORT.md`): 5 wild Unown in 73 counted encounters and no freeze. 3F 2 of 17, 4F 1 of 6, 5F 1 of 39, 6F 1 of 11. One was caught and shows as No 201 with its letter.
  - Not done: the optional encounter-page.py check.
- Added: 2026-12-22
- Last updated: 2026-12-22

## [BG-10] Held-item evolutions can't be triggered (King's Rock, Metal Coat, Dragon Scale, Up-Grade, Deep Sea items)
- Status: Closed (2026-12-22, PR 11 merged into dev at f0f75575b; fix in 6d210f913, 3e7928f66 and 548f9bbb5)
- Severity: Med
- Repro (from code, not observed in play):
  1. Get a King's Rock and a Poliwhirl.
  2. In the bag, choose USE on the King's Rock.
- Expected / Actual: Expected: pick Poliwhirl and it evolves into Politoed. Actual: Oak's "this isn't the time to use that" message.
- Suspected cause:
  - Verified in code: commit 5bf7cadf8 changed these from trade evolutions to `EVO_ITEM` in src/data/pokemon/evolution.h, but the items were not made usable. In src/data/items.json all six are still `ITEM_TYPE_BAG_MENU` with `FieldUseFunc_OakStopsYou`.
  - Verified in code: they have no entry in `gItemEffectTable` (src/data/pokemon/item_effects.h), and `IS_POKEMON_ITEM` (include/constants/items.h:462) stops at the last berry, below these item IDs.
  - Affected: Politoed, Slowking, Steelix, Scizor, Kingdra, Porygon2, Huntail, Gorebyss.
- Proposed fix:
  - Set the six items to `ITEM_TYPE_PARTY_MENU` with `FieldUseFunc_EvoItem`, like the Sun Stone.
  - Give them an `ITEM4_EVO_STONE` effect. `gItemEffectTable` is indexed by `item - ITEM_POTION`, so either extend it and `IS_POKEMON_ITEM` or special-case these items. Check every user of both, including the battle AI.
  - Check that they still work as held items.
- Fix (commit 6d210f913, branch `bug/held-item-evolutions`): the six items now work like evolution stones.
  - src/data/items.json: all six are `ITEM_TYPE_PARTY_MENU` with `FieldUseFunc_EvoItem`. Hold effects unchanged.
  - src/data/pokemon/item_effects.h: `gItemEffectTable` extended to `ITEM_UP_GRADE`; the six items share `sItemEffect_EvoHeldItem`. Other held items in that range are NULL (no effect).
  - include/constants/items.h: `IS_POKEMON_ITEM` now ends at `ITEM_UP_GRADE`, named `LAST_POKEMON_ITEM` (commit 3e7928f66). A `STATIC_ASSERT` after `gItemEffectTable` fails the build if the two disagree (verified by moving the limit).
  - src/party_menu.c:5319: `GetItemEffectType` now returns `ITEM_EFFECT_NONE` for items in the range with no table entry, such as Leftovers (commit 548f9bbb5). No current caller reaches this case (from code). Verified in play: USE on Leftovers, BlackGlasses, Quick Claw and BrightPowder gives Oak's message; with a temporary build that let them (and Silk Scarf) open the party screen, all five gave "It won't have any effect" and were not spent.
  - Re-verified in play after these changes: all eight evolutions. No regression in Water Stone, Moon Stone, Rare Candy, HP Up, PP Up, Potion, Super Potion or Revive in the field. Items were not tested in battle.
  - Verified in play, without the National Dex: before the fix, six of the eight did not evolve (Politoed and Slowking were not tried; the code gave them the same cause); all eight evolve after it and one item is spent. Metal Coat on Cyndaquil has no effect and is not spent. The party screen shows "No use." for Pokémon that can't evolve with it. GIVE still works (Metal Coat on Cyndaquil).
  - Not tested: hold effects in battle (that code and data are unchanged).
  - Verified in data: before the post-game, only Up-Grade can be obtained (held by wild Porygon, Route 10). King's Rock, Metal Coat, Dragon Scale and another Up-Grade are item balls on Five to Seven Island. The Deep Sea items and Clamperl can't be obtained. Moving them earlier is a separate balance decision.
- Added: 2026-12-22
- Last updated: 2026-12-22

## [BG-2] Viridian Gym hangs on entry (WEATHER_DROUGHT)
- Status: Closed (2026-12-21, workaround). Branch `fix/viridian-gym-drought-weather` (9ecdbc8) is merged into dev (dev at 4a9e4b9). data/maps/ViridianCity_Gym/map.json:8 is now `"weather": "WEATHER_NONE"`. Drought weather in the gym returns only through PF-17.
- Severity: High (softlock entering a gym on the critical path)
- Repro:
  1. On dev, enter Viridian Gym.
- Expected / Actual: The map loads and the player has control. / The screen stays black and the game hangs.
- Suspected cause (from the PF-17 write-up, not re-checked here): commit 2103aab27 set the gym to `WEATHER_DROUGHT`. FireRed's `LoadDroughtWeatherPalette` is an empty stub (src/field_weather.c:890-895), so `loadDroughtPalsIndex` never reaches 32 and `Drought_Main` step 2 (src/field_weather_effects.c:237) loops forever.
- Proposed fix:
  - Workaround (on the branch): set Viridian Gym to `WEATHER_NONE`.
  - Proper fix: PF-17. Restoring the stub alone stops the hang but gives a wrong tint, so don't merge that piece by itself.
- Added: 2026-12-21

## [BG-1] Pallet Town parcel NPC: talking to her before the trigger tile skips the Oak's Parcel handoff
- Status: Closed (2026-12-20, commit add2389 on dev)
- Severity: Med (the parcel is missed on this path; confirm whether the normal Viridian Mart delivery still works as a fallback)
- Repro:
  1. Leave Oak's Lab at the start of the game. The Pallet Town NPC who gives Oak's Parcel as a shortcut is standing on the route toward Route 1.
  2. Instead of walking into her trigger square, talk to her first. She says something about copying a Trainer Tips sign.
  3. Walk past her toward Route 1.
- Expected: She stops the player and hands over Oak's Parcel, the same as when the player walks into the trigger square.
- Actual: She never stops the player and no parcel is given. On reloading Pallet Town she resets to her normal position.
- Suspected cause (hypothesis, not verified): the parcel handoff is attached only to the trigger square's script. The NPC's own talk script is a separate entry point that has different dialogue and doesn't give the item or advance the same state. Check the Pallet Town map scripts (coord event vs. object event script) and the var/flag the trigger gates on.
- Proposed fix (either):
  - A. Make the NPC's initial talk script the same as the trigger square's script, as one shared label that both entry points reach, guarded by the same flag/var.
  - B. Extend the trigger to every square around her for the post-lab sequence, so the handoff fires however the player approaches.
  - Peer note: A removes the divergence at its source, since both entry points run the same logic. B only closes the walk-adjacent cases and leaves the talk path inconsistent. A is the more robust choice. B could be added on top if she should also stop players who walk past without talking.
  - Whichever is used, set the handoff flag inside the shared script so the parcel can't be given twice.
- Fix (option A), in data/maps/PalletTown/scripts.inc:
  - Both entry points now call the shared subroutine `PalletTown_EventScript_GetOaksParcelEarlier`: the trigger square (`PalletTown_EventScript_SignLadyTrigger`) and the talk script (`PalletTown_EventScript_SignLady` → `goto_if_eq SIGN_LADY_READY, TRUE, PalletTown_EventScript_SignLadyStartShowSign`).
  - Double-give guard: the shared script sets `VAR_MAP_SCENE_PALLET_TOWN_SIGN_LADY = 1` and `SIGN_LADY_READY = FALSE` before `giveitem_msg ITEM_OAKS_PARCEL`. After that, talking to her goes to `SignLadyJustShowedSign`.
  - The shared script also sets `VAR_MAP_SCENE_VIRIDIAN_CITY_MART = 1` and `VAR_MAP_SCENE_PALLET_TOWN_PROFESSOR_OAKS_LAB = 5`, so the Viridian Mart delivery is skipped and Oak's Lab plays the correct scene.
  - data/text/sign_lady.inc: `PalletTown_Text_SignsAreUsefulArentThey` now reads "Please deliver that to PROF. OAK!". The unused sign-copying dialogue was removed.
- Added: 2026-12-20
