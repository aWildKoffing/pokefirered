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

## [AW-3] Level-up learnset revision (original 252)
- Source: PF-8
- Status: Needs testing (balance playtest)
- Context: Learnsets revised for the original 252 species (commit 7fe1b1c). Base stats tweaked in the same period (333c6c7).
- Playtest notes from one Totodile run to badge 6 (2026-12-22 on 234a849e3; details in (local, gitignored) `playtests/2026-12-22-REPORT.md`):
  - Ampharos learns ThunderPunch at 30, now physical, and Shock Wave only at 38. Flaaffy evolves at 30 and learns Shock Wave at 32, so evolving on time leaves ThunderShock as the only special Electric move for 8 levels. TM34 covers it.
  - Feraligatr has no level-up Water move between Water Gun (17) and Hydro Pump (58), the same gap as vanilla. TM03 covers it.
- Playtest notes from six runs to badge 5 (2026-12-24 on bbd349437; details in (local, gitignored) `playtests/2026-12-24-REPORT.md`). Levels read from src/data/pokemon/level_up_learnsets.h:
  - Jumpluff has no attack stronger than Absorb and Tackle until Mega Drain at 44 (Skiploom 36, Hoppip 30).
  - Houndoom has only Ember for Fire up to at least 46. Houndour learns Flamethrower at 43, so evolving at 24 costs it.
  - Treecko's line has only Absorb for Grass until Leaf Blade at 29.
  - Wild Cubone at L6-8 in Mt. Moon know only Growl and Tail Whip; Bone Club comes at 9.
- Remaining: Balance pass through playtesting. Hoenn species learnsets not yet covered by this pass; decide whether they're in scope. PF-9 (TM learnsets) is still open.
- Last updated: 2026-12-24

## [AW-5] Rival cast: first appearances + canon rival rework
- Source: SL-1
- Status: In progress
- Context:
  - New trainers (include/constants/opponents.h:754-756, src/data/trainers.h:7426-7455): `TRAINER_BRITTANY_EARLY` (Viridian Forest, commit f33f37b), `TRAINER_NICK_CERULEAN` (suspicious music, Brendan pic, c076161), `TRAINER_BEN_MT_MOON` (Challenger class, custom moves, setup AI, c559f23).
  - Canon rival: victory text added, and battles reworked through SS Anne with per-starter variants for the 6 new starters (commit 9dbedae; since AW-10 these are parties in src/data/rival_parties.h, not trainer IDs).
  - Added Yang's first battle on Route 19's beach (11,13), after Koga, as the user asked 2026-12-23: `TRAINER_YANG_ROUTE19` (746, include/constants/opponents.h:757), Challenger class, src/data/trainers.h:7456. Team: Nidoking 42, Lapras 42, Umbreon 43, Scizor 45 (src/data/trainer_parties.h:10817), between Koga's ace (44) and Sabrina's (46). He faces the sea and only battles when talked to.
    - Win or lose, the scene goes on (`RIVAL_BATTLE_HEAL_AFTER`: no whiteout, no money lost, party healed). He gives a Metal Coat, and then talks about a strong Pokémon in the Seafoam Islands (data/maps/Route19/scripts.inc:14).
    - `Route19_OnTransition` (scripts.inc:6) hides him until `FLAG_DEFEATED_KOGA`, and again once `FLAG_GOT_METAL_COAT_FROM_YANG` (include/constants/flags.h:136) is set, so he is gone after the next map load. With a full bag he stays until the player has room.
    - Lowered the Challenger prize rate from 50 to 20 (src/battle_main.c:454) at the user's request 2026-12-23. Yang now pays ¥3,600 (was ¥9,000) and Ben ¥1,200 (was ¥3,000), both checked in battle. Only these two use the class.
    - `StartTrainerBattle` (src/battle_setup.c:931) treated any heal-after battle as Oak's tutorial, so Oak's lines appeared. It now needs the whole tutorial flag.
    - Verified in the emulator with temporary shortcuts, since reverted: not there before Koga; win, loss and full bag; gone after a reload; his colors after the battle; Oak's lab tutorial still works. With a level 42 team of five, the autopilot won one of three battles, all close.
  - Added gifts and a yes/no prompt to Nick's Cerulean battle, as the user asked 2026-12-24 (data/maps/CeruleanCity/scripts.inc:365):
    - He asks before the battle, and can be asked again after a no. He gives a Scope Lens if the player wins and a Macho Brace if the player loses, then flies away.
    - `VAR_CERULEAN_NICK_INTRO_DONE` is now `VAR_MAP_SCENE_CERULEAN_CITY_NICK` (same ID 0x408C, include/constants/vars.h:197) and holds his state, so no new flag was needed. He is hidden once it is 3. With a full bag he stays, and remembers which gift he owes.
    - Saves where he was beaten before this change see him once more, and he gives the Scope Lens without a battle.
    - His first line after winning is "Ahh, well." instead of "Hmph."
    - He wanders up to 3 squares from (39,11), like Ben (data/maps/CeruleanCity/map.json:193). Verified in the emulator: he stays in range, and holds still from the prompt until he flies away.
    - Verified in the emulator: win; loss (party forced to 1 HP); both with a full bag, a map reload, and then room made; saying no; `nick-returned.sav`. He was gone after a reload in every case where he gave the gift.
- Playtest: Brittany, Ben and Nick battled and beaten (2026-12-22 on 234a849e3; details in (local, gitignored) `playtests/2026-12-22-REPORT.md`). Nick returned after losing. Fixed 2026-12-24: he is now battled once, win or lose, and flies away afterwards (see BG-12).
- Playtest: Yang met in all six runs right after Koga, without shortcuts (2026-12-24 on bbd349437; details in (local, gitignored) `playtests/2026-12-24-REPORT.md`). Three wins and three losses with main teams of L36-47. Verified in play: Metal Coat after a win and after a loss, party healed and no money lost after a loss, ¥3,600 after a win, and gone after a map reload. Brittany and Ben were each beaten in all six runs. Nick was not battled.
- Remaining:
  - Jer has no trainer yet.
  - Yang says he may go to the Seafoam Islands. No encounter there exists.
  - Canon rival variants for Pokémon Tower, Silph, Route 22 (late), Champion and Champion rematch were added in e84cfc3cf (BG-5). Their difficulty is untested.
  - Trainer-ID capacity is resolved by AW-10: 53 IDs are free (747-799).
- Last updated: 2026-12-24

## [AW-6] Gym challenge rules
- Source: ad-hoc (related to PF-6 level caps)
- Status: Needs testing (playtest passed 2026-12-22)
- Context: gym leaders + Giovanni and the Elite 4 revised (gym-leaders branch). Rule set, verified in code:
  - Party limit: an official outside the gym refuses a party larger than the leader's own (`GetPartySizeLimit`, src/scrcmd.c:2268). Pewter 2, Cerulean 3, Vermilion 3, Celadon 4, Fuchsia 4, Saffron 4, Cinnabar 4, Viridian 5. He stops checking once the leader is beaten. Commits 821caf0, face3e4, fixed in 42d86d0b9, Fuchsia and Saffron added in b657f42bd (see BG-6), Cinnabar and Viridian in 3baba2de6 (AW-11). Viridian's official does not name the leader, whose identity is a secret until the battle. The number each official says is read from the same data since 3baba2de6, so it follows a change of party size (verified in the emulator at all eight gyms).
  - One attempt: a blocker on the exit mat keeps the player in until the leader is beaten, in all eight gyms (data/scripts/gym_exit_blocker.inc; d0b09ad, f3122883a, PR 2). Saffron Gym no longer allows Escape Rope or Dig.
  - Reward: two copies of the leader's TM (e514533). Brock TM39, Misty TM03, Lt. Surge TM34, Erika TM19, Koga TM06, Sabrina TM04, Blaine TM38, Giovanni TM26.
  - Weather (2103aab): Pewter sandstorm, Cerulean rain, Celadon shade, Fuchsia fog, Cinnabar `WEATHER_SUNNY` (no effect, see PF-17). None in the others.
- Remaining:
  - Playtest: passed in all eight gyms (2026-12-22 on 234a849e3; details in (local, gitignored) `playtests/2026-12-22-REPORT.md`): exit blocked before the leader and open after, two copies of the right TM, weather as listed. Cinnabar and Viridian were reached by warp with boosted stats, so their difficulty is untested.
  - Gym weather: the Viridian drought hang (BG-2) is closed with Viridian Gym set to `WEATHER_NONE`, and harsh-sun gyms are PF-17.
  - Playtest 2026-12-24 (six runs through Koga on bbd349437): two copies of each TM at all five gyms; parties at the limit let in at all five, and a party of 3 refused at Pewter. Koga's draws are BG-14. What is left to test is the difficulty of Cinnabar and Viridian.
- Last updated: 2026-12-24

## [AW-7] Early-game progression & content rebalance
- Source: ad-hoc
- Status: In progress (early game through Giovanni)
- Context: All starters added (Johto + Hoenn, dee3286). Encounter tables revised through Pokémon Tower / Power Plant (encounter-tables branch). Wild held items added to rare encounter slots (333c6c7). Early game reworked through Cerulean (0746497), with XP/difficulty curves (cfd51db41, 8b095e5). Mt Moon Rockets/fossils changed (c559f23, 7b7bb21). Mart offerings, Celadon Dept, and Game Corner tweaked (be89eac, 013ca14). Map collision fixes in Viridian Forest, Mt Moon, and others (0da8512, 3c006ca). Wild grass tables: early routes adjusted (c3f27fec3), Routes 12-18 and 21 reworked (519942484, PR 4). BR-4 has the full inventory.
  - Lt. Surge to Erika (397ceb0b7): trainer levels raised and teams varied. de7747195 switches Surge and Erika to `ITEM_CUSTOM_MOVES` in trainers.h, without which the branch did not build.
  - Lt. Surge to Erika, second pass (fe0b48ae5, branch `balance/surge-to-erika`): all 48 trainers on Routes 8-10, in Rock Tunnel and in the Celadon Gym changed in src/data/trainer_parties.h. Levels +3 (Route 9, gym) or +4 (Route 10, Rock Tunnel, Route 8), at most L28 outside the gym, and one Pokémon fewer in the 16 teams of three or more. Allen's Geodude and Ariana's Bellsprout evolved; other species, IVs and custom moves are unchanged, and teams still match the dialogue. S.S. Anne rival +4 in all nine starter versions (ace L24). Second Vs. Seeker teams of Chris (L27) and Megan (L25-27) raised to stay above their new first teams. Erika is unchanged.
  - Average ace went from L20.2 to 23.2 on Route 9, 20.4 to 24.4 on Route 10, 21.7 to 25.6 in Rock Tunnel, 22.6 to 26.4 on Route 8 and 25.0 to 28.0 in the gym. Exp for the segment went from 50.2k to 52.2k (+4%).
  - Erika to Koga (dbe62b6a3 and 41eff4f95, PR 16): all 96 trainers (98 parties) in the Rocket Hideout, Pokémon Tower (Kanto rival parties included), Routes 12-18 and the Fuchsia Gym changed in src/data/trainer_parties.h. Average ace per area went from L21-34 to L31-40, with fewer Pokémon per team and Johto species added. Teams still match the trainers' dialogue. Koga himself is unchanged.
  - Exp for that segment went from 144.6k to 162.9k (+13%). The xp_curve model puts a party of four at L41.7 before Koga (was L40.8).
  - Verified in play from three badge 4 saves (Cyndaquil, Squirtle, Bulbasaur): no losses, Koga beaten first try in 10-16 turns at an average of L41. The party's lead over the trainers' aces fell from +8 to +11 levels to about +2 to +4. The final build was replayed on the Hideout (B1F, B2F), Routes 12-18, the gym and Koga.
  - Vs. Seeker rematches unlocked on reaching Fuchsia (19dd6b182): the 11 on Routes 12-18 that had become weaker than the first battle went from L27-33 to L36-41. Each is the trainer's new first party 3-4 levels higher, with most species evolved. Exp for one round of all 11 is about the same as before (27.0k to 27.4k). Verified in play: all 11 fought with the Vs. Seeker after Koga (party L42-45), no losses or faints.
  - Played from a new game to Koga six times, three per mode (2026-12-24 on bbd349437; details in (local, gitignored) `playtests/2026-12-24-REPORT.md`). In Normal Mode the party's average lead over the trainers' aces was +5.8 from Surge to Erika, +0.4 in the Hideout and Tower, -0.1 on Routes 12-15 and 18, and -0.8 in the Fuchsia Gym. Its strongest member led by +11 before Erika and +6 after her. Misty took 1, 1 and 5 tries, Koga 1, 7 and 3, every other leader 1 or 2.
  - Mt. Moon fossils: both taken in five runs; still gone after leaving and coming back (checked once).
  - Playtest of the second pass (2026-12-24, on the ROM of fe0b48ae5, from saves of the six runs of 2026-12-24; logs in (local, gitignored) `playtests/2026-12-24-surge-erika-check-*`): 215 trainer battles, 7 lost. Verified: all 53 changed trainers and the six Johto/Hoenn rival parties in the ROM match the plan. For the same two teams, the party's average lead over the aces fell from +7.7 to +4.8 on Route 9, +9.0 to +5.3 on Route 10, +6.7 to +3.9 in Rock Tunnel and +7.8 to +4.4 on Route 8. The S.S. Anne rival was fought twice and won twice.
  - The Celadon Gym got much harder in Hard Mode: its trainers won 4 of 25 battles there (0 of 21 with the old levels), against Mary, Tina and Lisa (twice, the same team). One of the four teams had not bought healing items. In Normal Mode they won 1 of 27 (was 0 of 21), also without healing items. Not tested: Erika after the new gym trainers, and the raised rematches of Chris and Megan.
  - Decided 2026-12-24: keep the Celadon Gym trainers this hard. An unprepared party is meant to lose, especially in Hard Mode and with the Nuzlocke mode (PF-7) in mind.
  - Wild grass and cave levels raised to restore vanilla's gap below the route trainers (5695997d7, branch `balance/wild-levels`, src/data/wild_encounters.json, FireRed tables; species and rates unchanged). The gap from the trainers' average ace had grown from about 5 to 9 levels on Routes 8-10 and in Rock Tunnel, and from about 4 to 12 on Routes 12-18. New averages: Route 9 L18, Route 10 L19, Rock Tunnel 1F L19 and B1F L21, Routes 7 and 8 L21, Pokémon Tower L24-25, Route 12 L29, Route 13 L31, Route 14 L32, Routes 15, 17 and 18 L33, Route 16 L27 (vanilla's gap there is 9).
  - Verified: every FireRed encounter slot in the built ROM matches the data, and 59 wild Pokémon met on Routes 7, 8, 10, 14, 15, 16 and 18, Rock Tunnel 1F and Tower 4F were in the new ranges. Not met in play: Routes 9, 12, 13 and 17.
  - Safari Zone grass raised by 9 levels in all four areas (decided 2026-12-24): average L35, range L31-42, which keeps vanilla's gap below the Route 15 and 18 trainers and stays under Koga's Hard Mode cap of 43. Every slot checked in the built ROM, and six encounters in the Center area were L31-39 as expected. Verified in code: level has no effect on the odds of catching or fleeing there (src/battle_script_commands.c:9500, src/battle_ai_script_commands.c:1758), and Safari captures give no XP.
  - Surfing, Good Rod and Super Rod levels raised to follow the new grass on Route 12 (+4), Route 13 (+5), in Fuchsia City (+6) and in the four Safari Zone areas (785ce8d05, branch `balance/water-levels`, src/data/wild_encounters.json, FireRed tables; species and rates unchanged). Averages for surf / Good Rod / Super Rod: Route 12 L30/27/30, Route 13 L31/28/31, Fuchsia L32/29/32, Safari Zone L32/29/33 (at most L42, because both rods work before Koga and his Hard Mode cap is 43). The Old Rod is unchanged. The other water tables of PR 35 were already at or above the nearby grass.
  - Decided 2026-12-24: the water on Routes 19-21, in Pallet and in Cinnabar waits for the trainers there. Surfing on Routes 19-21 is only 1-3 levels below them already. Planned: about +6 (surf L34-36) once they are raised.
  - Verified: every FireRed encounter slot in the built ROM matches the data, and four wild Pokémon met while surfing on Route 13 were L30-33. Not met in play: fishing anywhere, and surfing on Route 12, in Fuchsia and in the Safari Zone.
  - Koga to Giovanni (05567b202, branch `claude/great-hellman-ee049d`). Trainers: 90 parties in Silph Co., the Fighting Dojo, the Saffron Gym, on Routes 19-21, in Pokémon Mansion and the Cinnabar Gym changed in src/data/trainer_parties.h, four of them switched to `NO_ITEM_CUSTOM_MOVES` in src/data/trainers.h so that Muk, Grimer and Staryu teams do not stack evasion moves. Average ace, bosses excluded: Silph Co. 28.4 to 38.8, Dojo 33.4 to 40.8, Saffron Gym 34.4 to 42.1, Route 19 28.9 to 40.4, Route 20 31.1 to 42.0, Route 21 31.9 to 42.2, Mansion 33.7 to 44.1, Cinnabar Gym 37.4 to 47.1. Teams are smaller (about 2 Pokémon), more evolved, with some Johto species. Silph Co. bosses: rival ace 40 to 43, Archer 38 to 42, Giovanni 41 to 44. Silph Co. stops near L40 because it opens after Mr. Fuji's rescue, so it can be cleared before Koga.
  - Decided 2026-12-24: Blaine +3 (47/47/49/52) and Giovanni in Viridian +5 (50/50/52/52/55). Their Hard Mode caps become 51 and 54. Sabrina (46), Yang (45) and the postgame rematches on Routes 19-21 (L47-55) are unchanged.
  - Exp from Silph Co. through Blaine goes up 16%. The xp_curve model puts a party of four at L46.7 before Sabrina (was 46.2) and L50.8 before Blaine (was 49.8).
  - Wild levels after Koga raised with them (src/data/wild_encounters.json, FireRed tables; species and rates unchanged), at most L45, Sabrina's cap. Averages: surfing on Routes 19-21, in Pallet and in Cinnabar L34-36, Good Rod L30-31, Super Rod L35; Route 21 grass L37; Seafoam Islands caves L35-39, surfing L36, Good Rod L30-31, Super Rod L35; Pokémon Mansion L38-39; Power Plant L33. The Old Rod is unchanged.
  - Verified: `make` builds without warnings; all 100 changed parties, every other trainer party and all 2176 FireRed encounter slots in the built ROM match the source.
  - Played on that build from older saves (2026-12-24; logs in (local, gitignored) `playtests/2026-12-24-koga-blaine-*`): 143 trainer battles, 3 lost. The two teams of the AW-14 playtest led the aces by +15 and +8 in Silph Co. before; now by +6.4 and -0.4. In the Saffron Gym +12 and +5 became +5.4 and -1.3, and on Route 19 they lead by +8.5 and +1.8. The larger lead is a team of three with a water starter.
  - Blaine at 52: beaten by both teams, first try at L51 average (Surf swept him), second try at L43. Giovanni at 55: beaten first try by the L52 team, lost twice to the L43-44 team, which had skipped Routes 19-21 and the Dojo.
  - Hard Mode: a team of four (L39-44) from after Yang beat the 19 Silph Co. battles it fought, rival, Archer and Giovanni included, without a loss, and then the Saffron Gym trainers with three Pokémon (four faints, four Revives). Its Charizard left Silph Co. at L47, over Sabrina's cap of 45.
  - 34 wild Pokémon met on Routes 19-21 and in the Mansion were all in the new ranges. Not met in play: Seafoam Islands, Power Plant, fishing, Pallet and Cinnabar surfing. Not fought: Sabrina after the new gym trainers, four trainers on Route 20 and part of Route 21 and the Mansion, and Blaine or Giovanni in Hard Mode.
  - Viridian Gym trainers raised to L49-51 (decided 2026-12-24), the first pass left them at an average ace of 39.9: all eight parties in src/data/trainer_parties.h, average ace now 50.3, team size 3.0 to 2.1, exp 28.0k to 31.1k. Rhydon, Machamp, Steelix, Golem and Donphan replace duplicates and unevolved Pokémon.
  - Played with the same two teams: 16 battles, none lost. The L51-53 team needed 7 Hyper or Super Potions between battles, the L42-43 team 15 and a Revive, with one faint.
- Remaining: Play Erika after the new gym trainers, and the raised rematches of Chris and Megan. Playtest the balance of the raised wild levels, and of the new Route 16, 17 and 21 tables. The team at L43-44 has not met Giovanni since the Viridian Gym trainers were raised. Sevii Islands 1-3 trainers average L36-38. Beyond Giovanni see BR-6.
- Last updated: 2026-12-24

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

## [AW-11] Hard Mode option
- Source: PF-6
- Status: Needs testing (played through Koga 2026-12-23; lockout fixed)
- Context (3baba2de6, PR 14):
  - Chosen in the bedroom at the start of a new game, before the player can move, and confirmed with Yes/No (data/maps/PalletTown_PlayersHouse_2F/scripts.inc:28). Stored in `FLAG_SYS_HARD_MODE` (include/constants/flags.h:1377). Nothing changes it afterwards. Saves made before this are in Normal Mode.
  - No items in battle: trainer battles refuse the bag (src/battle_main.c:3189). In wild battles only Poké Balls can be used (`OpenContextMenu`, src/item_menu.c:1347). Opponents still use their items, and held items still work.
  - Battle style: always Set in battle (src/battle_main.c:2263), and locked in the option menu (src/option_menu.c:421).
  - No XP from captures: forced off in battle (src/battle_main.c:2283), and the GBA Kid refuses to change it (AW-4).
  - Level caps: new script command `checkgymlevelcap` (`ScrCmd_checkgymlevelcap`, src/scrcmd.c:2323). The cap is the level of the leader's strongest Pokémon minus 1, read from the trainer data, so it follows any rebalance. Currently Brock 13, Misty 20, Lt. Surge 25, Erika 31, Koga 43, Sabrina 45, Blaine 51, Giovanni 54 (the last two since the AW-7 pass of 2026-12-24). The official checks the party on entry, before the party limit (AW-6), until the leader is beaten. Eggs are ignored.
  - The Trainer Card shows each gym's cap in its empty badge slot, in Hard Mode and Nuzlocke Mode (requested by the user 2026-12-25; `PrintGymLevelCapsOnCard`, src/trainer_card.c:1268). The badge replaces it once won. It is the number the official says, so it includes a cap raised by a loss. It takes the place of the slot's small number, which Normal Mode still shows. Verified in the emulator with flags and caps set in memory: both modes and Normal Mode; no, some and all badges; raised caps, also 100; turning the card over and back. Not tested: the card in the Union Room, which shows no badges or caps.
  - Cinnabar and Viridian had no official. Decided 2026-12-23: they get one in every mode, like the other gyms, with the party limit (AW-6) and the Hard Mode level cap (3baba2de6).
  - The playtest tool's `intro` takes `HARD`.
  - Verified in the emulator: the choice (both modes, declining, B does nothing). All eight gyms let a party in at the cap and refuse one level above it, and let it in again in Normal Mode or once the leader is beaten. Bag, switch prompt and capture XP compared between the modes. Misty still uses her Super Potion. Bag refused in the first rival battle. GBA Kid. Party limit in Hard Mode. Cinnabar and Viridian in both modes: party at and over the limit, and leader beaten; in Normal Mode, gym still locked.
  - Played from a new game through Koga three times (2026-12-23, PR 14 merged with dev e181c2727; details in (local, gitignored) `playtests/2026-12-23-REPORT-hard-mode.md`). All three beat Koga, with 9-11 trainer battles lost each and 73-172 minutes of grinding, all of it before Misty and Lt. Surge or earlier. Tries per leader in the three runs: Brock 1/2/2, Misty 5/1/4, Lt. Surge 2/4/1, Erika 1/2/3, Koga 2/1/1. Double battles and the old man's catching tutorial work.
  - Verified in play: a loss can lock the team out. The official checks the level cap on every entry until the leader is beaten, but the gym's trainers and the leader's own Pokémon give experience, so a Pokémon that entered at the cap is refused on the retry (Misty twice, Lt. Surge, Koga). Levels cannot go down, so the player has to raise others.
  - Lockout fixed (bb4ca886e, PR 18). Decided 2026-12-23: a loss raises that gym's cap to the highest level in the party that lost, never below the normal cap. `RaiseGymLevelCapAfterWhiteOut` (src/field_specials.c:2573) runs on every whiteout on a gym's map in Hard Mode (src/overworld.c:250) and stores the level in `VAR_GYM_LEVEL_CAPS` (0x408D, 8 variables that were unused, so the save layout is the same). `GetGymLevelCap` (src/scrcmd.c:2292) uses it, and the official states the raised cap. Rejected: no experience at the cap (feels bad to play), leaving the gym at will (does not cover the leader's own experience), a flat +1 (too little at Erika and Koga by estimate).
  - Verified in the emulator, some cases with levels, HP or map set in memory: after a real loss to Koga a party with a L44 is let in again, and once trained to L45 on Route 18 it is refused with "Lv. 44". Losing to a gym trainer (Misty's) and fainting from poison count too. A party that lost below the cap keeps the normal cap. A later loss never lowers it. Each of the eight gyms has its own value. Losses outside gyms and in Normal Mode change nothing. The value survives saving.
- Remaining:
  - Decide what to do about passing a cap before reaching the gym, which the lockout fix does not change: clearing Mt. Moon puts a team of three at L18-20, against Misty's cap of 20.
  - Consider whether leaders should still heal in Hard Mode: Erika and Koga each won a battle by healing their last or second Pokémon from 2% and 32% to full.
  - Decide how a benched Pokémon should be kept under a cap. Played three more times through Koga (2026-12-24 on bbd349437; details in (local, gitignored) `playtests/2026-12-24-REPORT.md`): all three beat him. The starter was over the cap at 8 of 15 gym entries, from trainers and wild hunts before the gym: Viridian Forest and Route 2 for Brock, Mt. Moon and Routes 24-25 for Misty. The raised cap after a loss let the same team back in at Pewter, Vermilion and Celadon. Four other Pokémon passed the cap while benched, by being switched in, and had to stay in the PC: Noctowl L27, Weepinbell L27 and Dugtrio L26 at Vermilion, Fearow L45 at Fuchsia.
  - Tested 2026-12-24, all as intended: in battle the Berry Pouch and Teachy TV offer only CANCEL; the Teachy TV's catching and status programmes play to the end; a Pokémon over the cap is refused, and let in as an Egg. The pouch, berries and Egg were written to emulated memory.
  - Played after Koga once (2026-12-24, AW-7): Silph Co. and the Saffron Gym trainers. Not tested in play: Sabrina and everything after her.
- Last updated: 2026-12-25

## [AW-12] Custom overworld sprites
- Source: ad-hoc (related to SL-1, AW-5)
- Status: In progress
- Context (branch `add-new-sprites`, off dev 234a849e3):
  - Added the Rocket Admin (design approved by the user 2026-12-23), `OBJ_EVENT_GFX_ROCKET_ADMIN` (152, include/constants/event_objects.h:158), art in graphics/object_events/pics/people/rocket_admin.png. It uses the shared `npc_white` palette, and combines the Rocker's head with a recolored Scientist coat.
  - Added Brittany, `OBJ_EVENT_GFX_BRITTANY` (153, include/constants/event_objects.h:159), art in graphics/object_events/pics/people/brittany.png: long red hair with orange highlights and a purple headband, no hat (chosen by the user 2026-12-23 over twin tails and three other styles). It uses the shared `npc_blue` palette; the hair is based on Daisy and the body on Woman_1. She replaces RS May in data/maps/ViridianForest/map.json.
  - Added Nick's map sprite, `OBJ_EVENT_GFX_NICK` (154, include/constants/event_objects.h:160), art in graphics/object_events/pics/people/nick.png: bald, dark brown beard, closed grey coat, hands in his pockets. It uses the shared `npc_white` palette; the head is based on Blaine and the coat on Scientist. He replaces RS Brendan in data/maps/CeruleanCity/map.json. Design approved by the user 2026-12-23.
  - Added the Rocket Admin's battle portrait, `TRAINER_PIC_ROCKET_ADMIN` (148), art in graphics/trainers/front_pics/rocket_admin_front_pic.png: open black coat with a red lining and swept-back blond hair, based on Drake's body and Maxie's head. Added the class `TRAINER_CLASS_ROCKET_ADMIN` (108, "ROCKET ADMIN"), prize money 10 like the Magma and Aqua Admins (src/battle_main.c:469). Archer uses both (below).
  - Added Brittany's battle portrait, `TRAINER_PIC_BRITTANY` (149), art in graphics/trainers/front_pics/brittany_front_pic.png: skipping while tossing a ball, with a purple headband, based on the RS Cooltrainer (chosen by the user 2026-12-23 over a version with a bow). `TRAINER_BRITTANY_EARLY` uses it (src/data/trainers.h:7429).
  - Added two battle portraits for Nick, `TRAINER_PIC_NICK` (150) and `TRAINER_PIC_NICK_CHAMPION` (151), art in graphics/trainers/front_pics/nick_front_pic.png and nick_champion_front_pic.png: bald, dark brown beard, the same grey coat. Design approved by the user 2026-12-23. In the first the coat is closed and his hands are in his pockets; `TRAINER_NICK_CERULEAN` uses it (src/data/trainers.h:7439). In the second the coat is open with a gold lining and he raises a Premier Ball, his signature ball; it is meant for a later battle at full strength and no trainer uses it yet. Based on Giovanni, Maxie and Blaine.
  - Added Ben's map sprite, `OBJ_EVENT_GFX_BEN` (155, include/constants/event_objects.h:161), art in graphics/object_events/pics/people/ben.png: curly blond hair, red tee, gold chain and blue jeans, to match his Mt. Moon portrait. It uses the shared `npc_blue` palette; the body is based on Rocker. He replaces Youngster in data/maps/MtMoon_B2F/map.json. Design approved by the user 2026-12-23.
  - Added two battle portraits for Ben, `TRAINER_PIC_BEN` (152) and `TRAINER_PIC_BEN_LATE` (153), art in graphics/trainers/front_pics/ben_front_pic.png and ben_late_front_pic.png: short curly blond hair, a small smirk, a gold chain, a fitted tee and baggy jeans. Poses chosen by the user 2026-12-23. In the first he kneels in a red tee, tossing a ball (based on Sidney); `TRAINER_BEN_MT_MOON` uses it (src/data/trainers.h:7449). In the second he stands with his arms crossed and one eyebrow raised, in a charcoal tee (based on Brock, chosen by the user 2026-12-23 over two other cocky poses); it is meant for a later battle and no trainer uses it yet. The Mt. Moon portrait's design was approved by the user 2026-12-23.
  - Added Yang's map sprite, `OBJ_EVENT_GFX_YANG` (156, include/constants/event_objects.h:162), art in graphics/object_events/pics/people/yang.png: bald, brown skin, black moustache, dark green shirt, blue jeans; the head is based on Nick. He has his own palette in `PALSLOT_NPC_SPECIAL` (chosen by the user 2026-12-23), because no shared palette has brown skin, plus a paler one for reflections (src/event_object_movement.c:471, :502, :605, :625). He cannot share a map with the Seagallop, S.S. Anne or Meteorite, which use the same slot. Placed on Route 19 (AW-5). Design approved by the user 2026-12-23.
  - Added a battle portrait for Yang, `TRAINER_PIC_YANG` (154), art in graphics/trainers/front_pics/yang_front_pic.png: bald, brown skin, thin black moustache, dark green long-sleeved shirt, baggy jeans, tossing a ball (based on Giovanni's body and Nick's head). Pose chosen by the user 2026-12-23 over two others, a version with a beanie and two with the ball held in his hand. Design approved by the user 2026-12-23. `TRAINER_YANG_ROUTE19` uses it (AW-5).
  - The Rocket Admin is now ARCHER (name chosen by the user 2026-12-23), in place of three grunts and the warehouse Admin (SL-3). The trainer IDs, parties, and script, text and object names are named after him (`TRAINER_ROCKET_ADMIN_ARCHER_*`, `sParty_RocketAdminArcher*`, `*_EventScript_Archer`); the trainer ID numbers are unchanged.
    - Rocket Hideout B4F, a guard at Giovanni's door: `TRAINER_ROCKET_ADMIN_ARCHER_HIDEOUT` (src/data/trainers.h:3666), Koffing 31 and Houndour 32, one Super Potion and the smarter AI flags. Koffing replaced the grunt's Arbok 32: it is his own Pokémon in Gen 2, and becomes his Weezing.
    - Pokémon Tower 7F: `TRAINER_ROCKET_ADMIN_ARCHER_POKEMON_TOWER` (:3706), Golbat 32 and Houndoom 33. The Houndoom is the user's from 6dd591186. Golbat added 2026-12-23 at the user's request, so that Koffing and Golbat each appear once before Silph Co.; also the smarter AI flags.
    - Silph Co. 11F, the last guard before Giovanni: `TRAINER_ROCKET_ADMIN_ARCHER_SILPH` (:3906), Golbat 36, Weezing 36, Houndoom 38, one Hyper Potion (was Cubone, Drowzee and Marowak 32).
    - Five Island warehouse: `TRAINER_ROCKET_ADMIN_ARCHER_WAREHOUSE` (:5436), Crobat 53 (was Golbat), Weezing 54, Houndoom 55. The user asked for Archer here 2026-12-23. His first line now recalls the earlier battles; the rest is vanilla.
    - Verified in the emulator with temporary shortcuts, since reverted: map sprite, portrait, title, lines and battle in all four places; the Hideout door still opens after both guards; he still leaves the Tower. Autopilot results: Hideout, four at L32, three wins in 5-9 turns with a faint in two; Tower, four at L33, three wins in 7-9 turns with a faint in one; Silph, four at L37, won in 11 turns with one fainted; warehouse, six at L55, two wins in 9 and 17 turns with one and two fainted.
  - Archer was met without shortcuts in all six runs of 2026-12-24 (bbd349437), in the Hideout and the Tower: twelve wins in 5-11 turns, with one faint in six of them. Brittany's, Ben's and Yang's battles were played in all six runs too.
  - Steps for adding more sprites, portraits and classes are in docs/adding_overworld_sprites.md.
  - Verified: builds without warnings. In the emulator, all nine frames and the mirrored right-facing ones match the PNG for all five sprites, and dialogue is blue for the Admin, Nick, Ben and Yang, and red for Brittany. Tested with temporary map edits in the Cerulean Pokémon Center, Viridian Forest, Cerulean City and Viridian City, since reverted. Yang's reflection in Viridian's pond has the right colors, and his colors are kept after closing the bag. Brittany's challenge in Viridian Forest was played from being spotted to the end of the battle, by temporarily clearing her trainer flag. The Admin's portrait, title and prize money were checked in a full battle by temporarily giving them to a Cerulean Gym trainer, since reverted. Nick's Cerulean battle was played to the end, and his second portrait was checked in the same battle. Ben's Mt. Moon battle was played to the end, and his second portrait and Yang's were checked there through temporary swaps, since reverted.
- Remaining:
  - Later battles for the second portraits of Nick and Ben.
- Last updated: 2026-12-24

## [AW-14] Mart stock and money sinks
- Source: ad-hoc
- Status: Needs testing (playtest passed 2026-12-24; decisions left)
- Context: the 2026-12-24 playtests held ¥43,000-58,000 at Erika and ¥99,000-130,000 at Koga with little to spend it on. Changes (44fc80586, branch `feature/mart-expansion`):
  - PP items: Ether in every Mart from Cerulean on, Max Ether from Fuchsia on, Elixir from Saffron on, and Max Elixir in Cinnabar, the Sevii Islands, the Indigo Plateau and Trainer Tower. Celadon 3F keeps Ether, Max Ether and Elixir; its Max Elixir is gone, and PP Up moved to the 5F vitamin counter. Viridian, Pewter and the Two Island stall are unchanged.
  - Celadon 2F TMs grow with the number of badges, whichever they are: 7 TMs, then 13, 19, 24, 32 and 35 at 4, 5, 6, 7 and 8 badges (data/maps/CeladonCity_DepartmentStore_2F/scripts.inc:46). One list, newest tier first; each badge count starts at its own label. Until 8 badges the clerk says that new TMs come in every so often.
  - TM prices (src/data/items.json): 2000 for TM10, 17, 44, 45, 46; 3000 for TM37; 4000 for TM01, 04, 06, 08, 19, 22, 31, 40, 42, 47; 5500 for TM29, 36; 7500 for TM26, 50. Selling them pays half, so found and gift copies are worth more too.
  - Not sold on purpose: the six Game Corner TMs (TM02, 13, 23, 24, 30, 35), the three rooftop TMs (TM16, 20, 33), and TM09, 12, 32, 41, 48, 49.
  - Celadon 4F lists Moon and Sun Stones, but they are out of stock until `FLAG_DEFEATED_KOGA` (`IsItemOutOfStock`, src/shop.c).
  - TM tiers changed after the playtest (user decision, 05b031fa8): TM46 Thief added at 4 badges for ¥2,000; TM42 Facade moved from 6 badges to 4, TM44 Rest from 4 to the first tier, TM40 Aerial Ace from 4 to 5, and TM06 Toxic from 5 to 6. Water Pulse, Shock Wave and Rock Tomb stay, because Celadon sells all eight leaders' TMs. Verified in the emulator: the list at 3-8 badges, and each of the five bought.
  - Game Corner TM prizes raised after the playtest (user decision, 05b031fa8): TM13, 24, 30 and 35 cost 3,500 coins (¥58,000), up from 2,500; TM23 costs 2,500, up from 1,800 (data/maps/CeladonCity_GameCorner_PrizeRoom/scripts.inc:297, menu text in src/strings.c:440). TM02 and the Pokémon and item prizes are unchanged. Verified in the emulator: all six TMs bought at the exact price and refused one coin short, and one bought with ¥58,000 of coins.
  - Safari Balls removed from Fuchsia (BG-7). Poké Balls stay at ¥150 (user decision).
  - Verified in the emulator, with badges and money set in memory: TM count, top item and a purchase at 0 and 3-8 badges; Moon and Sun Stones refused before Koga and sold after; Ether in Cerulean, Vermilion, Lavender and Fuchsia; Max Ether and Elixir on 3F; PP Up on 5F. The other Marts were checked in the built ROM only.
- Playtest (2026-12-24 on f9eea9b95; details in (local, gitignored) `playtests/2026-12-24-REPORT-aw14-marts.md`): run A, a new game to 8 badges; run B, an older save from 5 to 8 badges.
  - TM tiers: no sign that they make Sabrina, Blaine or Giovanni too easy. No tier TM was used against the first two. Run B used Psychic against Giovanni, lost once at L40-52 and won at L43-52.
  - Money: run A held ¥23,000 at Erika and ¥51,000 at Koga. After Koga it grew again, to ¥98,000 at 8 badges.
  - PP items: PP was restored before six leader fights, twice with key moves at 0 PP.
  - The Game Corner mattered more than the shelf. Each run spent ¥80,000 on coins. Thunderbolt (then 2,500 coins) beat three of Koga's four Pokémon with one Ampharos; Koga had taken 18 battles for 6 wins before.
  - The 2,500-coin pack stays as it is. It is a convenience: the same coins cost ¥45,000 in 500 packs, so it saves ¥5,000 and unlocks nothing. What made Thunderbolt cheap was its prize cost, 2,500 coins against 4,000 in vanilla, so that was raised instead.
  - Not tested: Elite Four, Sevii Islands, Hard Mode, the 7-badge shelf in play. Vitamins, PP Up, stones and Max Elixir were not bought.
- Remaining:
  - Check in a playthrough that a 3,500-coin TM is a real choice before Erika: run A reached Celadon with ¥58,944, and the older runs held ¥43,000-58,000 at Erika.
  - Decide whether money needs a sink after Koga.
- Last updated: 2026-12-24

## [AW-15] Nuzlocke Mode
- Source: PF-7
- Status: In progress (rules implemented and checked in the emulator; not played past Lt. Surge)
- Context (branch feature/nuzlocke-mode):
  - Third option in the bedroom's mode menu (data/maps/PalletTown_PlayersHouse_2F/scripts.inc:46). It sets `FLAG_SYS_HARD_MODE` and `FLAG_SYS_NUZLOCKE_MODE` (include/constants/flags.h:1380), so every Hard Mode rule (AW-11) applies. The rules live in src/nuzlocke.c.
  - The rules start with the Pokédex, because Oak hands out the first Poké Balls with it (`IsNuzlockeActive`, src/nuzlocke.c:16). Losing the lab battle, or fainting on Route 1 before that, has no lasting effect.
  - One encounter per area (spec, user 2026-12-24). An area is the "met at" name on the summary screen (`GetCurrentRegionMapSectionId`), so grass, water, fishing and all floors under one name share it. The first wild Pokémon uses it up whether it is caught or not. A species already caught in the Pokédex only uses it up if it is caught again, which the player may choose to do (user decision, 2026-12-24; `NuzlockeRegisterCatch`, src/battle_script_commands.c). Shiny Pokémon can always be caught and never use up an area. Static Pokémon (Snorlax, the legendaries) follow the area rule like any other (user decision, 2026-12-24). Used areas are stored in 16 bytes of the save that were unused (`nuzlockeAreasUsed`, include/global.h:820), so the save layout is the same.
  - In a used area, balls are refused, and not used up, from the bag (src/item_use.c:769) and in the Safari Zone (src/battle_main.c:3236). Tower ghosts don't count, because they can't be caught.
  - Death is permanent. A Pokémon at 0 HP after a battle or from poison gets a flag in its own data (`isDead`, include/pokemon.h:115; 1 of 4 unused bits), which stays with it in the PC and the save. Pokémon Centers, Revives, Rare Candies and the PC leave it at 0 HP, and it can't be given in an in-game trade.
  - Whiteout: the first living Pokémon found in the PC swaps places with the first party member (`NuzlockeReplaceLostParty`, src/nuzlocke.c:112). With none left, the run is over: the game erases the save, says so, and resets to the title screen (user decision, 2026-12-24; src/field_screen_effect.c:423). The whole cartridge save is erased, Hall of Fame included, before the message, so a reset can't prevent it. A run that was never saved erases nothing, because the save then belongs to another game (`gDifferentSaveFile`). The mode's description in the bedroom warns about it.
  - Nick (Cerulean) and Yang (Route 19) heal the party after a loss in the other modes. Here such a loss is a normal whiteout, and they can be battled again.
  - Experience stops at the next gym's level cap (user decision, 2026-12-25; `NuzlockeLimitExpGain`, src/nuzlocke.c:167). Before, a run could be locked out for good: the few Pokémon left passed the cap (AW-11), and nothing else could be raised.
    - The cap is the lowest one among the leaders not beaten yet (`GetNextGymLevelCap`, src/field_specials.c:2653), so it follows the trainer data. There is none inside the gym of an unbeaten leader, or after the eighth badge.
    - A gain that would pass the cap is cut to land on it. A Pokémon at the cap gets nothing and its share is lost, as at L100 (user decision). Rare Candies have no effect and are not used up. The Day Care stops at the cap too.
    - The officials still check levels (user decision). Beating a later gym first can therefore still leave the party over the cap of an earlier one, such as Koga before Erika, and so can a wild Pokémon caught above it.
    - Hard Mode is unchanged. There, no experience at the cap was rejected (AW-11).
    - Verified in the emulator, with foe levels, candies and Day Care steps set in memory: a large gain cut to L13, nothing after that, a partner's share halved, normal experience in Pewter Gym up to L14, L20 as the next cap after Brock, candies below and at the cap, the Route 5 Day Care below the cap (stops at 31, Erika's) and above it (no gain), and Hard Mode without the stop.
  - The playtest tool's `intro` takes `NUZLOCKE`, and its `heal` accepts dead Pokémon.
  - Verified in the emulator, some cases with the flag, HP, poison or boxes set in memory: the menu and its text; a lost lab battle; encounters on Route 1 (first, second, duplicate, new species after a duplicate); on Route 15, running from a duplicate and catching one, and a shiny caught in a used and in an open area (made shiny in memory); in the Safari Zone, a refusal and a ball thrown at a duplicate; deaths from poison and in battle; healing at a Center; Revive, Rare Candy, Moon Stone and Super Potion on a dead Pokémon; PC deposit and withdrawal; save and reload; whiteout with and without Pokémon in the PC; the save erased at the end of a saved run, kept for a run that was never saved, and kept when the PC still has Pokémon; losing to Yang in this mode and in Hard Mode.
- Playtest (2026-12-25, six runs; details in (local, gitignored) `playtests/2026-12-25-REPORT-nuzlocke.md`): none got past Mt. Moon, so Koga is untested. The rules themselves worked in normal play.
- Playtest with the experience stop (2026-12-25 on 771676c14, three runs; details in (local, gitignored) `playtests/2026-12-25-REPORT-nuzlocke-2.md`):
  - The stop works. In 987 battles nothing passed the cap outside a gym, and no run was refused at a gym for its levels. Brock was beaten in all three without a loss in the gym.
  - None reached Koga: one ended at Ben (Mt. Moon), one after Misty, one at Lt. Surge with two badges. Each time, one strong and fast Pokémon killed the whole team (Porygon, Starmie, Raichu).
  - After losing the main team, the PC fallback works but did not save a run: what is left is far below the next opponents, and most encounters are used.
- Rechecked after merging dev 0889c6ec6 (AW-17), in the emulator with HP, poison and boxes set in memory: a new game with a colour in this mode; the end of a run with the save erased, and with the save kept for a run that was never saved; a whiteout with a full party of six and one Pokémon in the PC; 45 wild battles without experience for a Pokémon at the cap, while one below it grew.
- Remaining:
  - Play past Lt. Surge, through Koga at least.
  - Not handled: dead Pokémon can still use field moves (kept on purpose, so that nobody gets stuck without Surf), and can be left at the Day Care or traded by link. Gifts and trades are free. Pokémon at the Day Care don't count as left when a run ends, so the save is erased even if a living one is there (user decision, 2026-12-24); Eggs don't count either. A reset or power-off between the lost battle and the erasing (a few seconds) still avoids it. Mail held by the first party member is lost in the whiteout swap. Trainer Tower and link battles don't kill.
  - Not tested: anything after Lt. Surge, double battles and the Four Island Day Care with the experience stop, surfing and fishing encounters, scripted and roaming Pokémon, ghosts, in-game trades, Nick, mail, Trainer Tower.
- Last updated: 2026-12-25

## [AW-16] Lantern and Oil (Flash alternative)
- Source: PF-3
- Status: Needs testing (tested in the emulator; not yet in a full playthrough)
- Context (d3ed41514, branch `feature/oil-item`):
  - Decided 2026-12-24: Oil needs a Lantern, which comes from Diglett's Cave at the Route 2 end; Oil lasts 200 steps and costs ¥250; it also works on the Flash-gated floors of the Cerulean Cave rework (PF-2). Nothing more is needed for that: it works on any map with `requires_flash`.
  - `ITEM_LANTERN` (347, an unused slot): key item with its own icon. The Hiker who found Rock Tunnel too dark gives it to anyone who talks to him, once (`FLAG_GOT_LANTERN`, 0x242, unused before; data/maps/DiglettsCave_NorthEntrance/scripts.inc:9).
  - Until the player has the Lantern, the Gentleman in the Route 10 Pokémon Center says that a Hiker might part with his, and is probably exploring a different cave by now (vague on purpose, user decision 2026-12-24); after that he has his old line (data/maps/Route10_PokemonCenter_1F/scripts.inc:25). Both verified in the emulator.
  - `ITEM_OIL` (87, an unused slot): sold in Cerulean and Lavender, the towns on either side of Rock Tunnel (data/maps/CeruleanCity_Mart/scripts.inc:35, data/maps/LavenderTown_Mart/scripts.inc:40). The icon is the Powder Jar's in new colours (graphics/items/icon_palettes/oil.pal).
  - Used from the bag in a dark cave, Oil lights it fully (`FieldUseFunc_Oil`, src/item_use.c:574). It is refused, and not spent, without a Lantern in the bag, or where it is already bright: outside dark caves, under Flash, or while an earlier Oil burns.
  - Steps count down everywhere, like Repel's (`UpdateOilCounter`, src/overworld.c:974), in `VAR_OIL_STEP_COUNT` (0x4029, unused before, so the save layout is the same). What is left still lights the cave after changing floors or going outside and back. When it runs out in a dark cave, the light closes in around the player (data/scripts/oil.inc).
  - The Flash animation could only grow the light. It can now shrink it too, and Flash can be used while Oil burns (src/field_screen_effect.c:119, 198).
  - Verified in the emulator with the final values: the Hiker's gift and what he says afterwards; Oil refused without a Lantern; ¥250 in Lavender; 200 steps, burning out in the dark, and a second Oil.
  - Verified before the Lantern was added, at 300 steps: bought in both Marts; burning out outside and under Flash (which stays lit); refused outside caves and under Flash; both floors; Escape Rope; saving and loading while lit; Repel running out on the same step; Flash alone as before.
  - Rock Tunnel needs two Oil. Crossed on two from Route 10 to Lavender with the tunnel's trainers already beaten: 260 steps inside, the second Oil lit after 208, 117 steps of light left on reaching Lavender.
  - Quest Log playback verified with a scene of using Oil and one in which it burns out, on a save with `FLAG_SYS_CAN_LINK_WITH_RS` set by hand (before that flag, using an item does not start a scene). Playback burns no steps, shows no burn-out message, and the real step count and light are back afterwards. The scene of using Oil was dark at first; fixed in 7c2f6f4d6 by recording the event after the light is on.
- Remaining:
  - Check in a playthrough that players find the Lantern: Diglett's Cave is off the way from Vermilion to Rock Tunnel, and the only hint is on Route 10, just before the tunnel, and does not name the cave.
- Last updated: 2026-12-24

## [AW-17] Colour choice for Red and Leaf
- Source: PF-5
- Status: Needs testing (implemented and checked in the emulator; no playthrough yet)
- Context (fca0444c3, PR 41; branch feature/player-colours, off dev eb719f67c):
  - After boy or girl, Oak asks for a colour: red (the original), blue, green, purple or black (four extra colours chosen by the user 2026-12-25). The picture changes with the cursor (`Task_OakSpeech_AskPlayerColor`, src/oak_speech.c:1335). It recolours Red's cap and vest, and Leaf's skirt and hat trim.
  - Saved in `playerColor` (include/global.h:345), a byte that was unused, so the save layout is the same. Older saves have 0 there and stay red.
  - The colours are in one table (src/player_color.c). They replace two entries (five in Oak's speech) after each player palette is loaded, so there are no new palette files. The surf blob and Fly bird share the map palette but do not use those entries.
  - Applied on the map, in reflections and on the naming screen (`RecolorPlayerObjectPalette`, src/event_object_movement.c:2152), and in battle, the pre-battle mugshot, Trainer Card, Hall of Fame, credits and town map. The Pokédex size comparison shows a black silhouette and needs nothing.
  - In both portraits, the Poké Ball, and in Leaf's portrait and intro picture her mouth, moved to colours of their own, so they stay red. The ball is now one shade of red instead of two.
  - Link partners see the original colours (user decision, 2026-12-25). On this side, other players in link rooms are drawn with your colour.
  - The playtest tool's `intro` takes `BLUE`, `GREEN`, `PURPLE` or `BLACK`.
  - Verified in the emulator, with colours, items and moves set in memory for the later screens: the menu for both characters (all colours, wrap-around, B does nothing) and the naming screen; walking, reflection, bike, fishing, surfing, Itemfinder, VS Seeker on foot, Fly out and in, town map; Trainer Card, also with the original colours; lab battle, trainer battle and throw, Safari battle, mugshot, Hall of Fame, credits; Quest Log scenes stay grey; saving and reloading; saves from before this change load. Each screen was seen in one or two colours, not all four.
- Remaining:
  - Not tested: a playthrough, link play, the VS Seeker on the bike, returning to a Safari battle from another screen (src/reshow_battle_screen.c:208).
- Last updated: 2026-12-25

## [AW-18] More playable characters
- Source: PF-19
- Status: Needs testing (all ten implemented and checked in the emulator; the user approved the back sprites on 2026-12-25; no playthrough yet)
- Context (branch feature/playable-characters, off dev 0889c6ec6; commit d1fd4ae17, PR https://github.com/aWildKoffing/pokefirered/pull/45):
  - After boy or girl, Oak asks which character the player is, then which colour (AW-17). The picture follows the cursor (`Task_OakSpeech_AskPlayerCharacter`, src/oak_speech.c:1348).
  - Characters chosen by the user 2026-12-25. Boy: Brendan, Youngster, Cooltrainer, Scientist, Hiker. Girl: May, Lass, Cooltrainer, Beauty, Battle Girl.
  - Saved in `playerCharacter` (include/global.h:346), a byte that was unused, so the save layout is the same. Older saves have 0 there and stay Red or Leaf.
  - One table describes the characters (src/player_character.c:82), and their map art is in src/data/object_events/player_characters.h. They keep Red's and Leaf's sprite IDs: `GetObjectEventGraphicsInfo` swaps the art (src/event_object_movement.c:2066) and `LoadPlayerObjectPalette` the colours (:2159). Red and Leaf's own art is untouched.
  - Brendan and May: Emerald's outfits and art, from pret/pokeemerald, for every screen. Made here from that art and FireRed's: the VS Seeker poses and the Fly frames. The colour choice changes Brendan's headband and bag (originally green) and May's outfit.
  - Cooltrainer (boy): the walking frames and portrait were in the game. The other map frames are Red's with the Cooltrainer's head and tracksuit. The back sprite is Steven's from Emerald with new hair, colours and cuffs. The credits run is Red's with a new head and recoloured clothes. A web search on 2026-12-25 found no free back sprites for the chosen classes; the PokéCommunity threads block automated reading, so they were not checked.
  - The other seven (2026-12-25; the user approved the Cooltrainer's back sprite first): map frames made the same way, with the walking frames recoloured to match each portrait, which the NPC versions could not do. Back sprites, each a new head on an official body: Youngster (Red's head, Wally's body), Scientist (Steven's body as a lab coat), Hiker (first the Pokedude's body; redrawn, see below), Lass and Cooltrainer (girl) (Wally's body), Beauty and Battle Girl (May's body). The credits runs are Red's and Leaf's with new heads.
  - Back sprites after the user's first review (2026-12-25), for everyone but Brendan and May: every hand now fits the ball. Youngster, Lass, Cooltrainer (girl), Beauty, Battle Girl and Hiker have Red's or Leaf's throwing hands; for the boy Cooltrainer and the Scientist the ball moved instead. Each character has its own ball position (`heldBallX`, `heldBallY`, include/player_character.h:33), read by `AnimTask_ThrowBallSpecial` (src/battle_anim_special.c:759). The girls have Leaf's face, so eyes and outlines match hers; Beauty and Battle Girl have her throwing arm; Beauty's hair is narrower at the ends; the Scientist has a new profile and glasses. The Hiker was redrawn from Red's frames, wider, with the portrait's cap, dark beard and grey pack; he no longer uses the Pokedude's body. Hair is outlined in black on its shaded side, like Red's and Leaf's.
  - After the second review (2026-12-25): the ball sits 3 pixels further into the boy Cooltrainer's and the Scientist's hand (`heldBallX` 24, `heldBallY` 5, src/player_character.c:136 and :164). The raised arm of the second throw frame was redrawn for Youngster, Beauty and the Hiker. Battle Girl's neck is wider, and the girl Cooltrainer has a visible neck and collar (head 3 pixels higher). The Youngster's and Hiker's caps are outlined all round. The Hiker's shoulder is behind his pack in both raised-arm frames, and his throw frame has a new hand and thicker arms. The user is fine with the Hiker keeping the wide-brimmed hat on the map and in the credits.
  - After the third review (2026-12-25): Battle Girl has her earlier raised arm back (May's), and Lass and the girl Cooltrainer now use the same arm with their own skin and sleeve. The Hiker's near shoulder is 2 pixels wider in the throw frame, and his outstretched arm and hand were redrawn with the Youngster's hand.
  - Verified in the emulator after each round: Safari Ball throw for all twelve characters, trainer battle throw for the eight redrawn ones.
  - What the colour choice changes: Youngster and Hiker, the shirt; Scientist, the shirt and trousers under the white coat, and the flask; Lass, the skirt and hair clip; Cooltrainer, the jacket; Beauty, the skirt; Battle Girl, the whole outfit.
  - Oak's speech shows the battle portrait of these characters (`LoadExtraCharacterTiles`, src/oak_speech.c:2152), so they look smaller there than Red and Leaf, who have larger art.
  - How to add the next one: docs/adding_player_characters.md. The scripts that made this art are in (local, gitignored) `playtests/2026-12-25-player-character-art/`.
  - Verified in the emulator for all ten, with items, moves and the character set in memory for the later screens: both menus and all five colours, naming screen, walking, running, reflection, bike, fishing, surfing, Itemfinder, VS Seeker on foot and on the bike, Fly, Trainer Card, trainer battle with its mugshot and throw, Safari Ball throw, Hall of Fame, credits. Quest Log scenes were checked with Brendan, May and Battle Girl. Each screen was seen in one or two colours; every colour was checked on the art itself. New games started normally, saved and reloaded. Red and Leaf look as before in the menu, a battle, and (Leaf) the credits. Frames were also scanned for holes and palette mismatches, and all 770 map frames of the ten characters were read back from the built ROM and match the PNGs.
  - After merging dev with Nuzlocke Mode and the Trainer Card level caps (2026-12-25), rechecked in the emulator for all twelve: bike, surfing, fishing, Trainer Card, Fly, VS Seeker, trainer battle intro and throw, Safari Ball throw, Hall of Fame, credits. New games in Normal, Hard and Nuzlocke Mode with a new character show the right picture, colour and level caps on the Trainer Card.
  - Review images for the seven are in (local, gitignored) `playtests/2026-12-25-player-character-art/review/`.
- Remaining:
  - Not tested: a playthrough. Link play is out of scope (user decision, 2026-12-25): partners see Red or Leaf, and in link rooms other players are drawn as your character.
- Last updated: 2026-12-25

## [AW-19] Tool for player character art
- Source: ad-hoc (user request, 2026-12-25), follow-up of AW-18
- Status: Needs testing
- Context (branch feature/player-character-tool, off dev b5e66a4f6; commit c006a16c1, PR https://github.com/aWildKoffing/pokefirered/pull/46):
  - `tools/player_characters/player_characters.py` turns the local scripts that made AW-18's map art into one tool. `make` builds a character's map sprites, palettes and credits run from settings in `characters.py`; `look`, `check` and `sheet` help to write the settings and review the result, and `save` puts a character into a copy of a .sav for testing. Usage: tools/player_characters/README.md.
  - `.claude/skills/player-characters/SKILL.md`: the workflow, what the user's reviews of AW-18 taught about back sprites, and how to check a throw in the game.
  - Has settings for the seven characters made that way. Brendan, May and the boy Cooltrainer were made differently, so they only have `check` and `sheet`. Portraits and back sprites stay hand-drawn.
  - No game code or art changed.
  - Verified: `make` reproduces all 77 files of the seven characters exactly. `check --rom` finds no problems in the ten characters, and all 770 map frames match the built ROM. Planted mistakes (missing file, wrong size, wrong palette, too many colors, empty frame, changed pixel against the ROM, no recolorable clothes) are all reported. A trial Picnicker, not kept, got every map frame from 12 lines of settings. Saves made with `save` load, and show the character on the Trainer Card, in a trainer, a wild and a Safari battle.
- Remaining:
  - Not tested: the credits settings with a new head, and using the tool for a character that goes into the game.
- Last updated: 2026-12-25

## [AW-20] Show move category (physical/special/status) in UI
- Source: PF-16
- Status: Needs testing
- Context (branch feature/move-split-ui, off dev fed8dab44; commits 00f66b3e7 and 8f4b0683e, PR https://github.com/aWildKoffing/pokefirered/pull/48):
  - Three 24x12 badges, in the free space of graphics/interface/menu_info.png and the type badges' palette: burst on red = physical, rings on blue = special, two-tone circle on grey = status. `MENU_INFO_ICON_SPLIT + MOVE_SPLIT(move)` (include/menu.h:17, src/list_menu.c:79) draws them with `BlitMenuInfoIcon`.
  - Summary screen: the badge is to the right of POWER on the move details page (src/pokemon_summary_screen.c:2897), so it also shows when choosing a move to forget.
  - Battle: the badge replaces the "TYPE/" label in front of the type name (src/battle_controller_player.c:1422). It uses the former zero-size `B_WIN_DUMMY` window, now `B_WIN_MOVE_SPLIT`, and 3 tiles taken from `B_WIN_MOVE_TYPE` (src/battle_bg.c:216, 234). The palette goes in BG slot 12, which no battle code loads (src/battle_bg.c:702).
  - TM Case and move relearner (added at the user's request, 2026-12-25): the badge replaces the TYPE label, which the user chose from a mockup (src/tm_case.c:1558, src/learn_move.c:819). The label comes back on CLOSE and CANCEL.
  - Verified by screenshot (saves/surf.sav of the local run 2026-12-25-c4-hard, and a new game): all three badges on both screens, no badge on CANCEL, the fifth move when learning a TM. In battle: moving the cursor, cancelling a move swap, after a move animation, after returning from the bag, the first rival battle (its own controller), and both Pokémon of a double battle.
  - Verified by screenshot: all three badges in the TM Case, CLOSE, and the badge with the USE/GIVE/EXIT menu open. In the relearner, physical and status badges, CANCEL, and the way through the move replacement screen, using the Two Island script from a temporary NPC edit that is removed again.
- Remaining:
  - User review of the badge art, and of dropping the "TYPE/" label in battle.
  - Not tested: link battles, the old man's and the Poké Dude's battles, Transform, and a special move in the relearner's list.
- Last updated: 2026-12-25

## [AW-21] Tools and a skill for NPC characters
- Source: ad-hoc (user request, 2026-12-25), follow-up of AW-12
- Status: Needs testing
- Context (branch feature/npc-character-tool, off dev fed8dab44; commit 2c952deb2, PR https://github.com/aWildKoffing/pokefirered/pull/47):
  - `tools/npc_characters/npc_characters.py` turns the local scripts of AW-12 into one tool. `add` makes the code changes for a map sprite, a portrait and a palette of its own; `gallery` and `look` compare and read official art; `check` finds mistakes in the art, the code and the ROM; `frames` finds the walking frames in screenshots. It uses the drawing functions of tools/player_characters.
  - `tools/npc_characters/teams.py` designs a trainer's team from the game's own data: levels on a map, moves of a species, coverage and weaknesses, balanced suggestions. Usage of both: tools/npc_characters/README.md.
  - `.claude/skills/npc-characters/SKILL.md`: the workflow, what the user's reviews of five characters taught, script examples to copy, and how to test.
  - docs/adding_overworld_sprites.md points to the tool, and its line numbers are up to date.
  - No game code or art changed.
  - Verified: `check --rom` finds no problems in the five characters and their seven portraits. Two throwaway characters, one with a palette of its own, were drawn with the tool's functions, added, built without warnings, and seen in the emulator: all 12 walking frames each from 90 screenshots, text color, reflection, and a portrait in battle. They are removed again. Six planted mistakes were all reported. `teams.py check` gives the same coverage and weaknesses for Yang's team as the analysis made when it was designed.
- Remaining:
  - Not tested: using the skill for a character that goes into the game.
- Last updated: 2026-12-25
