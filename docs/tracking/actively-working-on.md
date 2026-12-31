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
- Playtest notes from one Treecko run to badge 5 (played, 2026-12-25 on b5e66a4f6; run folder (local, gitignored) `playtests/2026-12-25-c5-normal-treecko`):
  - Grovyle fought from L16 to L28 with Absorb as its only Grass attack; Leaf Blade came at 29. TM09 Bullet Seed, a visible item in Mt. Moon 1F, covers the gap (not used in this run).
  - Flareon from an Eevee caught at L14 and given a Fire Stone on the first visit to Celadon (L23) has no Fire attack: Ember was at 16, Flame Wheel comes at 36.
  - Wild Vulpix at L20 on Route 8 knows Tail Whip, Roar, Quick Attack and Will-O-Wisp. Ember (L1) has been pushed out, so it has no Fire attack until Flamethrower at 29.
  - So neither early Fire type could attack with Fire before Erika. Growlithe, met on Route 7 at L21, keeps Ember (read from the table, not caught).
- Playtest notes from a Nuzlocke run to badge 5 (played, 2026-12-27 on 72ddfc776; run folder (local, gitignored) `playtests/2026-12-27-nuzlocke-2`): a Vulpix caught at L21 on Route 7 again had no Fire attack until Flamethrower at 29, so it was raised eight levels without one.
- Remaining: Balance pass through playtesting. Hoenn species learnsets not yet covered by this pass; decide whether they're in scope. PF-9 (TM learnsets) is still open. The user will fill some of the gaps above personally (2026-12-25).
- Last updated: 2026-12-27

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
- Playtest: late canon rival (played, 2026-12-25 on b5e66a4f6; run folders (local, gitignored) `playtests/2026-12-25-c2-A-totodile`, `-c2-B-torchic-late` and `-bg5-silph`). Provisional: two teams, both raised before the Koga to Giovanni level pass, and one try per battle.
  - Silph Co. (ace 43): won first try by a team at L43-50 (8 turns, no faint).
  - Route 22, late (ace 53): won first try by both, at L52-54 (16 turns) and L44-52 (12 turns), no faints.
  - Champion (ace 63): won first try by both, at L56-61 (25 turns) and by L52-56 with two of its five already fainted (28 turns). He used Full Restore three times in a row on Alakazam at 2-8% HP.
- Playtest: Nick (played, 2026-12-25 on b5e66a4f6, run folder (local, gitignored) `playtests/2026-12-25-c5-normal-treecko`): asked first, then battled with a Nidorino L24 in the lead. His Beldum L20 lost in 5 turns, and he gave the Scope Lens. One win; the loss gift was not seen in play. Brittany and Ben were beaten in the same game.
  - Cerulean, S.S. Anne and Pokémon Tower (played, 2026-12-25; run folder (local, gitignored) `playtests/2026-12-25-c5-normal-treecko`, Treecko player): each won first try, at party averages of L18, L25 and L34 against aces of L18, L24 and L33, with no, one and no faint.
- Playtest: late canon rival in Hard Mode (played, 2026-12-27 on 72ddfc776; run folders (local, gitignored) `playtests/2026-12-27-hard-e4-1` and `-2`, two teams that differ in one member):
  - Route 22, late: won first try by both, at L47-52 (14 turns) and L44-52 (20 turns).
  - Champion: reached by one team, won first try at L54-59 (15 turns).
- Playtest: Champion rematch (rigged, 2026-12-27 on 72ddfc776; `FLAG_SYS_CAN_LINK_WITH_RS`, HP and position set in memory, so nothing about difficulty): the Totodile player's rematch ran from the intro to the Hall of Fame, six Pokémon at L72-75. The Torchic player's started and showed all six of his Pokémon, but was not finished.
- Remaining:
  - Jer has no trainer yet.
  - Yang says he may go to the Seafoam Islands. No encounter there exists.
  - Canon rival variants for Pokémon Tower, Silph, Route 22 (late), Champion and Champion rematch were added in e84cfc3cf (BG-5). Difficulty of the Champion rematch is untested (it needs the Sevii Islands story, data/maps/PokemonLeague_ChampionsRoom/scripts.inc:60); Silph, Route 22 and the Champion are in the playtest below.
  - Trainer-ID capacity is resolved by AW-10: 53 IDs are free (747-799).
- Last updated: 2026-12-27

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
  - Giovanni after the raised gym trainers (played, 2026-12-25 on b5e66a4f6; run folders (local, gitignored) `playtests/2026-12-25-c3-giovanni` and `-c3-giovanni-2`): the lower team of the last pass (L39-42 and a Blaziken L52, average 42) went in twice from `before-ViridianGym.sav`, with 9 Hyper and 7 Super Potions. Two copies of one team, so a small sample.
    - The eight gym trainers won 1 of 17 battles (Samuel, the last one) and used up every healing item in both copies.
    - Giovanni won 1 of 3. The loss came at 24% party health with an empty bag. Both wins (23 and 25 turns, three of five fainted, all three Potions of the ration and 2 and 4 Revives in battle) followed a trip to Cinnabar for 15 Hyper Potions and 5-6 Revives.
  - Hard Mode after Koga on the raised levels (played, 2026-12-25, details under AW-11): all trainers on Routes 19-21 except the one on Route 21 South that the tool could not reach, one Mansion trainer and the gyms of Sabrina, Blaine and Giovanni. The party of L43-50 lost none of its 27 route battles. Seafoam Islands B1F was entered: one encounter, Psyduck L37, in the new range.
  - New Normal Mode game to Koga (played, 2026-12-25 on b5e66a4f6; run folder (local, gitignored) `playtests/2026-12-25-c5-normal-treecko`; Treecko, party of four): 238 trainer battles, 3 lost (the lab rival, Lt. Surge, one in Rock Tunnel). Leaders: Brock, Misty, Erika and Koga first try, Lt. Surge second try. One run, so a hint, not a rate.
    - Erika after the new gym trainers: her eight trainers won 0 of 8 against a party averaging +4 over their aces, one Nidoking L40-42 doing most of the work. Erika was won first try in 10 turns, no faint. The other member of the party of four was a L23 Vulpix, so in effect three did it.
    - Raised Vs. Seeker rematches, both won: Megan (Pidgeotto 26, Raticate 26, Nidoran♂ 27, Meowth 25, Pikachu 26) in 14 turns and Chris (Growlithe 27, Charmander 27) in 3.
    - Party average minus trainers' ace: +0.8 on Route 9, +2.6 on Route 10, -0.4 in Rock Tunnel, +3.0 on Route 8, +1.7 to +2.5 on Routes 12-14, +0.8 on Route 15, +3.9 and +3.3 on Routes 16 and 17, +1.8 in the Fuchsia Gym.
    - Found in the Nuzlocke run (played, 2026-12-25, `playtests/2026-12-25-c6-nuzlocke-honest-2`): Lea and Jed on Route 16 (Rapidash and Ninetales L36, a double battle; L29 in the original game) stand on the way to the house with Fly and can be met before Erika, whose cap in Hard and Nuzlocke Mode is 31. They killed a L31 Fearow and a L22 Sandslash there. They stay as they are (user decision, 2026-12-25).
    - Wild levels: 478 wild Pokémon in the grass and caves of 32 maps, all inside the tables, including Routes 9 (5, L17-18), 12 (L28-32), 13 (L30-34) and 17 (22, L32-36), which had not been met before. Super Rod: Route 12 L28-32 (4), Route 13 L29-33 (3), Fuchsia L32-33 (2), all in range.
  - Hard Mode, Blaine again after leaders stopped healing (played, 2026-12-27 on 72ddfc776; run folders (local, gitignored) `playtests/2026-12-27-hard-blaine-1` to `-4`): 3 wins in 7 tries at L46-50 without a Water type (first tries 1 of 4, second tries 2 of 3). While he healed it was 0 of 4. The teams are copies of saves, so a small sample.
  - Hard Mode, Route 22 to the Champion (played, 2026-12-27 on 72ddfc776; run folders (local, gitignored) `playtests/2026-12-27-hard-e4-1` and `-2`): two teams that share Charizard, Marowak, Persian and Victreebel, with Golduck or Lapras as the fifth. First Hard Mode game taken to the Hall of Fame, at 29:36 of play time.
    - Victory Road: 24 trainer battles, none lost.
    - Won / tries: Lorelei 4 of 6 (both teams lost the first), Bruno 4 of 4, Agatha 4 of 4, Lance 1 of 4, Champion 1 of 1.
    - First tries at L50-58. After losing to Lance both teams trained to L54 or more in Victory Road (133 and 148 wild battles, about 90 and 105 minutes of play time). One then beat him, the other lost again and was stopped there.
  - Wild levels, the places not met before (played, 2026-12-27 on 72ddfc776; run folder (local, gitignored) `playtests/2026-12-27-coverage`): 122 wild Pokémon in 20 combinations of area and method, all inside the tables. Surfing on Routes 12, 19, 20 and 21 North, in Pallet, Fuchsia and the Safari Zone; Good Rod on Routes 12, 20 and 21 South, in Pallet, Fuchsia and the Safari Zone; Seafoam Islands 1F to B4F (caves); Route 21 North grass (L36-39); Power Plant (L30-38).
- Remaining: Not met in play: surfing in the Seafoam Islands (B3F and B4F, behind the boulder puzzle) and in Cinnabar, Route 21 South grass. Playtest the balance of the new Route 21 table. Sevii Islands 1-3 trainers average L36-38. Beyond Giovanni see BR-6.
- Last updated: 2026-12-27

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
  - A later battle for Ben's second portrait. Nick's is used on Mt. Silver (AW-27).
- Last updated: 2026-12-24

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
- Playtest (played, 2026-12-25 on b5e66a4f6, run folder (local, gitignored) `playtests/2026-12-25-c5-normal-treecko`): Battle Girl in purple from a new Normal Mode game to Koga, five badges, about 19 hours of play time. Right in every screenshot opened: indoors, outside, in the dark and lit Rock Tunnel, with the Vs. Seeker and while fishing.
- Remaining:
  - Not tested: a playthrough past Koga, or with the other nine. Link play is out of scope (user decision, 2026-12-25): partners see Red or Leaf, and in link rooms other players are drawn as your character.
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

## [AW-22] Review items, add new hold items from later gens
- Source: PF-14
- Status: In progress
- Objective (from PF-14): Audit item list; add newer-gen hold items (e.g. Black Sludge). Priority: Med. Wild held items in rare encounter slots are AW-7.
- Context (branch feature/black-sludge, off dev fed8dab44; commits 538a3d462, 0a7416072 and 4ff795f8e, PR https://github.com/aWildKoffing/pokefirered/pull/51):
  - Black Sludge (`ITEM_BLACK_SLUDGE`, 226) was half finished since 333c6c7f8: it showed the Leftovers icon, and its effect on other types was wrong (from reading the code, not reproduced: it ran a move's Toxic script after every move and never set the status).
  - Effect (src/battle_util.c:2626): at the end of each turn, Poison types regain 1/16 of their max HP, sharing the Leftovers code. Every other type except Steel loses 1/8 (`BattleScript_ItemHurtTurnDmg`, data/battle_scripts_1.s:4331). These are the numbers of the later games. Steel types are immune, unlike in the later games (user decision, 2026-12-25). The first version also exempted the Immunity ability; that is gone, as in the later games.
  - Icon: graphics/items/icons/black_sludge.png is now 24x24 with 16 colors, cut from the 32x32 sprite without changing its colors, and has its own palette (graphics/items/icon_palettes/black_sludge.pal). The description says it damages other types but Steel.
  - Unchanged: wild Muk and Weezing hold it in their rare slot (src/data/pokemon/species_info.h:2608 and :3221). It is not sold or placed anywhere.
  - Verified in the emulator: icon and text in the bag, giving it from the bag, summary screen; healing (also with Poison as second type, capped at full HP, nothing at full HP); damage once per turn to a Normal type and an Immunity holder, at least 1 HP; none to Steel as first or second type, on either side; Steel/Poison heals; a foe holding it, both sides holding it, a holder and a foe fainting from it (EXP is given); Leftovers as before. HP, types and items were set in memory for most of these.
  - Gen 4 comparison (2026-12-25, against the item lists and item data of pret/pokeplatinum and pret/pokeheartgold): 86 Gen 4 held items were missing here; 54 still are, after the 32 below were added. HeartGold/SoulSilver add no held effects to Platinum's; Platinum adds only the Griseous Orb to Diamond/Pearl.
    - New effects, usable here (32): Choice Scarf, Choice Specs, Life Orb, Expert Belt, Muscle Band, Wise Glasses, Focus Sash, Wide Lens, Zoom Lens, Metronome, Big Root, Light Clay, Damp/Heat/Icy/Smooth Rock, Grip Claw, Power Herb, Flame Orb, Toxic Orb, Sticky Barb, Iron Ball, Lagging Tail, Quick Powder, Destiny Knot, Shed Shell, and the six Power items for EVs (Bracer, Belt, Lens, Band, Anklet, Weight).
    - Same effect as another item (25): 16 plates and the Odd, Rock, Rose and Wave Incenses (type boosters), Luck Incense (Amulet Coin), Pure Incense (Cleanse Tag), Full Incense (Lagging Tail), Razor Claw (Scope Lens), Razor Fang (King's Rock).
    - No use without Gen 4 species (8): Protector, Electirizer, Magmarizer, Dubious Disc, Reaper Cloth, Adamant, Lustrous and Griseous Orb.
    - Berries (21): 17 that halve one super-effective hit (Chilan: Normal), Micle, Custap, Jaboca, Rowap.
    - Were weaker here than in Platinum (raised below): the 17 type boosters (10%, Platinum 20%), Sea Incense (5%, 20%), Lax Incense (5%, 10%), Sitrus Berry (30 HP, 25% of max HP).
    - Room: 29 unused item IDs (61 before the 32 new items). Berries must follow each other, with only 3 free IDs after Enigma Berry, and the Berry Pouch has 43 slots for 43 berries, so the 21 berries need a change to the save layout. Pokesprite has an icon for every missing item, and all fit 24x24 with 16 colors.
  - Added all 32 new effects (user decision, 2026-12-25; commit 0a7416072). IDs 227-252, and 113-118 for the Power items. Icons, palettes and prices as for Black Sludge and in Platinum. Rules and numbers follow Platinum's code; in particular: Life Orb takes no recoil from hitting a Substitute and shows no message, Grip Claw always gives the longest trap (6), Focus Sash needs full HP, Sticky Barb moves to an attacker without an item and shows no message, Metronome adds 10% per use in a row up to double.
    - Code: helpers (src/battle_util.c:2491), orbs and Sticky Barb at the end of the turn (src/battle_util.c:2901), damage boosts (src/battle_script_commands.c:1245), Focus Sash (:1648), Life Orb recoil (:4503), speed and Lagging Tail (src/battle_main.c:3423), Power items (src/pokemon.c:5730), Power Herb (data/battle_scripts_1.s:794).
    - The enemy AI's Trick lists (data/battle_ai_scripts.s) know the new Choice items and burdens, and the AI's switching respects Shed Shell.
  - Light Ball now doubles Pikachu's Attack as well as Sp. Atk (user decision, 2026-12-25; src/pokemon.c:2571). Platinum doubles the move's power for Pikachu, which has the same effect.
  - Verified in the emulator (new items): all 32 icons and texts in the bag; each effect against the same turn without the item, including the cases where it must do nothing; multi-hit, one-hit-KO and spread moves; both sides holding items; fainting from Life Orb and Sticky Barb. In a double battle (temporary build): Life Orb, Power Herb, Focus Sash, Lagging Tail, Metronome, both orbs, Sticky Barb and Black Sludge. Focus Band, Choice Band, Macho Brace, Leftovers and Black Sludge as before. Items, stats and moves were set in memory.
  - Raised the old items to Platinum's values (user decision, 2026-12-25; src/data/items.json): the 17 type boosters and Sea Incense to 20%, Lax Incense to 10%. Sitrus Berry restores 25% of max HP, held (`HOLD_EFFECT_RESTORE_HP_PERCENT`, src/battle_util.c) and from the bag (`ITEM6_HEAL_HP_QUARTER`, src/pokemon.c), as in Platinum. It heals less than the old 30 HP below 120 max HP. Enemy trainers' items change too.
  - Verified in the emulator (old items): x1.2 damage for all 18 boosters, 14 misses in 135 attacks against Lax Incense, Sitrus Berry held (above, at and below half HP, at least 1 HP, on a foe) and from the bag; Oran Berry and Berry Juice as before.
- Remaining:
  - Where the player gets the new items is AW-23 (none is sold, placed or held by wild Pokemon yet).
  - Not tested: link battles, the enemy AI's use of the new items, catching a wild Muk or Weezing that holds Black Sludge.
- Last updated: 2026-12-25

## [AW-23] Locations for the new held items
- Source: ad-hoc (user request, 2026-12-25), follow-up of AW-22
- Status: In progress (planning; only the Expert Belt is implemented, with AW-25)
- Context: the 32 held items of AW-22 cannot be obtained yet. The first plan is in [held-item-locations.md](held-item-locations.md): 7 items on wild Pokémon, 5 gifts, 9 as item balls or hidden items and 11 in a new counter in the Celadon Dept. Store. The strongest items come around Koga or later, shop prices are far above Platinum's because money was plentiful in the playtests, and Focus Sash is not sold.
  - Based on every item ball, hidden item, Mart, gift and wild held item in the source at 0dad2bd1c, the money figures of the AW-14 playtest, and Platinum's wild holders.
- Remaining:
  - User decisions, listed at the end of the plan: prices, Life Orb's place, number of Focus Sashes, Choice Band, Koga's daughter, the 50% slots, and whether PF-18 is done together with this.
  - Then implement in this order: wild holders, shop, item balls, gifts.
  - Playtest the balance from a save before Celadon.
- Last updated: 2026-12-25

## [AW-24] Make WEATHER_DROUGHT work as a harsh-sunlight map weather
- Source: PF-17
- Status: Needs testing (works in the emulator; waiting for the user's look)
- Objective (from PF-17): any map set to `WEATHER_DROUGHT` looks bright and hot, with Emerald's pulsing brightness, and its battles start in harsh sunlight. Priority: Low. This is the proper fix for BG-2.
- Context (branch claude/brave-kalam-5464d3, off dev 72ddfc776; commits 0fdfe4262 and 029e18305, PR https://github.com/aWildKoffing/pokefirered/pull/54):
  - Colour tables: `sDroughtWeatherColors` (src/field_weather.c:131), six tables of 8 KiB, copied from pokeemerald's graphics/weather/drought/colors_0.bin to colors_5.bin. pokeemerald's loose graphics/weather/drought0.bin to drought5.bin are different files that its code does not use. ROM data grows by 48 KiB; EWRAM is unchanged (261,068 B).
  - Filled in the parts FireRed left empty: the drought branch of `ApplyGammaShift` (src/field_weather.c:499), the lookup in `ApplyDroughtGammaShiftWithBlend` (:612) and `LoadDroughtWeatherPalette` (:927), whose empty body was the hang of BG-2.
  - Cinnabar Gym is now `WEATHER_DROUGHT` (data/maps/CinnabarIsland_Gym/map.json:8, was `WEATHER_SUNNY`), so all its battles, Blaine's too, have permanent sun. Viridian Gym stays `WEATHER_NONE` (user decision, 2026-12-29: drought does not suit it).
  - Out of scope, unchanged: the `StartDroughtWeatherBlend` flash (Groudon cutscene) and `WEATHER_SUNNY`.
  - Verified in the emulator (rigged: HP, stats, moves, flags and position set in memory), with the palettes compared to the tables on every frame:
    - Cinnabar Gym: entering by the door, leaving by the mat, the exit blocker, a quiz with its text and yes/no boxes, the Start menu, the bag and back, a trainer battle and back, and whiting out. No hang and no wrong colour, and every fade is smooth. The old code with the same map setting hangs.
    - Battles open with "The sunlight is strong." Against the same battle on the old build: Water Gun about x0.5, Flamethrower about x1.5, Solar Beam in one turn, Chlorophyll moves first.
    - With temporary ROM copies: Viridian Gym (entry, exit blocker) and Route 1 (outdoors, walking in grass, a wild battle in sun and fleeing).
  - Quest log fix (user request, 2026-12-29). After CONTINUE, the end of the recap wrote untinted colours to the screen in every weather. `RestoreScreenAfterPlayback` (src/quest_log.c:1242) now fades the map's own colours back in and lets the weather tint them on each frame (`ApplyWeatherToAllPals`, src/field_weather.c:904). This replaces `SlightlyDarkenPalsInWeather`, which only came close for rain, snow and shade.
    - Drought: the tint dropped out for up to about 35 frames, and the recap's banner lost its palette while sliding away.
    - Sandstorm and clouds (Pewter Gym, Routes 4 and 6): their sprites kept the default weather palette until the next reload, so the sand turned blue. `LoadCustomWeatherSpritePalette` (src/field_weather.c:920) now also saves its palette for the end of the recap.
    - Rain, thunder, downpour, snow and shade (Cerulean and Celadon Gym, Viridian Forest and others): the weather sprite palette stayed up to 6/31 off until the next reload.
    - Verified in the emulator, on every frame and against the palettes after a normal reload, both skipping the recap and watching it: weathers 0 to 14 on Route 1 (temporary ROM copies), and Pewter, Cerulean, Celadon and Cinnabar Gym, Routes 4 and 6, Viridian Forest and Pokemon Tower 5F as they are. The old build failed in all of those except clear, sunny, both fogs, ash and both underwater weathers. Text boxes are untinted after a recap.
  - Known fault (verified, no map is affected): a script that fades out and in without reloading the map tints it twice in drought, because `FadeScreen` keeps the tinted colours. Fix this before giving such a map drought. Viridian Gym has one, when Giovanni leaves (data/maps/ViridianCity_Gym/scripts.inc:10).
- Remaining:
  - Not tested: Blaine's own battle and the gym's difficulty with sun, real hardware, link play.
- Last updated: 2026-12-29

## [AW-26] Review/tweak/add abilities
- Source: PF-13
- Status: Needs testing (balance playtest)
- Objective (from PF-13): Audit current abilities, tweak as needed, add new ones. Priority: Med.
- Context (branch claude/friendly-wiles-05531a, commit 00437857a, off dev 5b41c92c0; dev 68c047377 merged in on 2026-12-31; PR https://github.com/aWildKoffing/pokefirered/pull/56). The review, with what was left out and why, is in [ability-review.md](ability-review.md).
  - Decisions: hidden abilities are not added (user, 2026-12-30). Which abilities to add was left to Claude: 11 from Gen 4, as the second ability of 26 species whose own were mostly weak. Seven relatives have their ability in both slots, so that no evolution ends without one.
  - Damage: Technician, Iron Fist and Reckless (src/pokemon.c:2533, :2645), Super Luck and Sniper (src/battle_script_commands.c:1226, :1268), Adaptability, Scrappy, Filter, Solid Rock and Tinted Lens (:1336-1370).
  - Sturdy also survives any hit from full HP with 1 HP, as in Gen 5 (user, 2026-12-30): `CheckFocusItem` (src/battle_script_commands.c:1672). It acts before a Focus Sash, which is then kept, and only stops the first hit of a multi-hit move. 17 species, also for trainers whose first ability it is.
  - Magic Guard: end of turn, Rough Skin, Black Sludge and Sticky Barb (src/battle_util.c:798-891, :2007, :2686, :2951), Life Orb, Spikes, sandstorm and hail (src/battle_script_commands.c:4550, :5216, :7528), recoil, crash and Liquid Ooze (data/battle_scripts_1.s). The enemy AI does not poison, burn or seed such a target (data/battle_ai_scripts.s).
  - Raised to Platinum's values: Rough Skin 1/16 to 1/8, Effect Spore 10% to 30% (src/battle_util.c:2002, :2018).
  - Pokemon in existing saves keep their ability. New ones of these species have the new one half of the time.
  - Story trainers' Pokemon have the first ability by default, because their personality value is always even (src/battle_main.c). The user wanted some to have the new ones, and a nature override like the one for moves (2026-12-30). Entries in src/data/trainer_parties.h now take two optional fields, in all four party formats: `.abilityNum = 1` for the second ability and `.nature = TRAINER_MON_NATURE(NATURE_X)` (include/battle.h:72, `ApplyTrainerMonOverrides` in src/battle_main.c:1541). They use a byte that was padding, so the entries are not larger.
  - `.abilityNum = 1` is set on 16 Pokemon of bosses from the Rocket Hideout on, chosen by Claude where it suits their moves: Giovanni's Persian and Kangaskhan (Hideout and Silph Co.), Koichi's Hitmonlee and Hitmonchan, Koga's Venomoth, Yang's Scizor, Sabrina's Mr. Mime, Bruno's Onix, Hitmonchan and Hitmonlee, and in the rematches Bruno's Steelix (both) and Hitmonchan and Lance's Kingdra. Left alone: Brock's Onix and Lt. Surge's Magnemite (Sturdy would mostly punish players who brought the right type) and the Eevee of Brittany's first battle.
  - Natures for all gym leaders except Misty, the Elite Four and the Champion, rematches and starter variants included (987cb6840; asked for by the user 2026-12-31, chosen by Claude): 178 entries in 33 parties. Misty had them too, until the playtest below (fadfdb374, user decision 2026-12-31): her three Pokemon are back to the natures that follow from the names, Starmie Careful. Before, they followed from the names, and many were bad (Bruno's Machamp Timid). Rules: never lower a stat that its attacks use, Speed for fast ones, power for slow ones, and Speed is only lowered at base 61 or less. The physical or special split is per move here. Three exceptions, where the move is weak filler: Tauros's Fire Blast, Onix's Dragon Breath (Bruno) and Espeon's Quick Attack. Brock's two got the defensive Impish.
  - Other trainers (rivals, Giovanni in the Hideout and Silph Co., Koichi, Yang and the other challengers, admins) have no nature set. The Hitmons of Koichi's rematch (AW-25) also have no `.abilityNum`, unlike those of his first battle.
- Verified in the emulator (rigged: moves, types, abilities, items, HP and status set in memory): each ability against the same turn without it, including cases where it must do nothing; all sources of damage that Magic Guard stops, and that attacks and Struggle still hurt; Spikes with a Clefairy of either ability; names and descriptions on the summary screen. 200 random turns with old abilities against the build before: 193 the same. The other 7 were recoil, crash or Liquid Ooze moves, where one more ability check in the script shifts the random numbers; the damage ranges are the same. The ability tests and the 200 turns were repeated after the changes to Sturdy and the trainers, with the same results; the Spikes test was not.
- Verified in the emulator (rigged), Sturdy: from full HP and below it, single hits, Double Kick, fixed damage, Self-Destruct, recoil moves, False Swipe, Endure, Horn Drill, with and without a Focus Sash, for both sides, and its description on the summary screen.
- Verified in the emulator (rigged: a trainer's party copied over Koga's in the ROM), overrides: all 25 natures in each of the four party formats, with both abilities; gender, level, moves and items unchanged. The 16 Pokemon above get their ability and keep their old nature and stats. In the ROM, no other trainer's party changed.
- Verified in the emulator (same rigged setup), natures: the 109 Pokemon in the 22 parties of the leaders, Elite Four and Champion (Kanto starters) had the chosen nature, with the same gender, ability, level, moves, items and HP as before. After the change to Misty, her party in battle is the same as before the natures. The 12 Johto and Hoenn starter parties of the Champion were checked in the ROM only.
- Playtest of the boss natures in Hard Mode (played from older saves, 2026-12-31; run folder (local, gitignored) `playtests/2026-12-31-boss-natures`): the same teams and strategy against this build and the one just before the natures, with the build hidden until each boss was finished. Won / tries, new and old natures:
  - Misty, Oddish or Bellsprout L19-20 and one partner: 6 of 15 and 10 of 15. With Flaaffy L19, Meowth and Bellsprout: 3 of 6 and 3 of 6; Flaaffy fainted every time and Bellsprout finished all six wins, because Misty switches Wooper in against Electric moves and Starmie beats Flaaffy. With an L18 Oddish without a strong Grass attack: 1 of 2 and 0 of 2. Small sample, not proven (p = 0.45).
  - Blaine: 3 of 4 and 2 of 4. Lance: 1 of 4 and 1 of 4. No sign that they got harder. The Blaine battles were without the harsh sunlight that his gym has since AW-24.
  - Lowering Starmie's `.iv` does nothing useful: 40 is only 4 IVs. Rigged check at L21, `.iv` 40 against 0: Sp. Atk 47 and 47, Speed 59 and 58, HP 57 and 56. Her nature matters more: Sp. Atk 42 with the old one (Careful), 47 with the one tested (Timid).
- Verified after merging dev (2026-12-31): it builds, the parties in the ROM have the same 106 changed entries as before the merge (of the first 747 trainers, so without Koichi's rematch), and in the emulator (rigged: flags, warps, HP) Blaine's Magmar is Hasty and his battle has permanent sun, and Koichi's rematch runs to its end.
- Remaining:
  - The user wants properly levelled counters (Flaaffy, Bellsprout, Oddish) to do well against Misty (2026-12-31). Flaaffy does not, with either set of natures. Idea, not decided: a weaker move than Water Pulse on Starmie.
  - Not tested: double and link battles, the AI against Magic Guard, a real evolution of an Eevee or Tyrogue with the second ability, balance in a played run (also of the 16 boss Pokemon and Sturdy). The AI does not know that Sturdy survives a hit from full HP, nor does it for a Focus Sash.
  - Numel, Camerupt, Absol and Illumise cannot be obtained yet (see BR-4).
  - Blaine with his new natures and the sun together (AW-24) is not playtested: his Fire moves are now about 1.5 times as strong, and Water moves half.
  - The other bosses with their natures are not playtested, Koga and Lorelei first (they took the most tries after these three, see AW-7).
  - User decision: natures for rivals, challengers and admins, and the second ability for the Hitmons of Koichi's rematch.
  - Decided 2026-12-30 (user): no Drizzle for Pelipper and no Drought for Torkoal.
- Last updated: 2026-12-31

## [AW-27] Mt Silver post-E4 area
- Source: PF-1
- Status: Playtested. Nick is at the summit for now
- Context (older commits call this entry AW-24 and AW-26; both numbers went to work that was merged first): Route 28 and Mt. Silver, laid out after HeartGold/SoulSilver. The connections, warps and item positions of the original were read from pret/pokeheartgold. Rock Climb walls are stairs.
  - Way in: a new west door in the Route 22 gatehouse (`Route22_NorthEntrance`, one column wider, so its events moved by x+1). A guard stands on the exit until `FLAG_SYS_GAME_CLEAR`.
  - Maps (11): `Route28`, `MtSilver_Exterior`, `MtSilver_PokemonCenter_1F` (no second floor), and in the new group `gMapGroup_MtSilver` the cave 1F/2F/3F, item chamber, hot spring, lower and upper mountainside, and summit. They have a group of their own because `mapNum` is an s8 and `gMapGroup_Dungeons` would pass 127.
  - As in Gen 4, the way up goes in and out of the mountain: 1F and the lower mountainside meet at 3 doors, 2F and the upper mountainside at 6.
  - Changed from Gen 4: Moltres's chamber is a hot spring that heals, behind the lake and waterfall of 1F (Moltres is on Mt. Ember here). 2F and 3F have ice to slide on. One-way ledges make the way down shorter. Snow from 2F up.
  - Needs no HM to reach the summit. Surf, Waterfall and Rock Smash open the hot spring, the lake shore and a room on 2F.
  - Encounters: L50-54 on Route 28 up to L61-66 on the summit. Larvitar in the cave (30% in the item chamber), Pupitar higher up, Tyranitar 2% on the summit, Dratini line and Lapras in the water and on 3F. FireRed and LeafGreen tables are the same.
  - Items: 17 item balls (flags 0x1FF-0x20F) and 9 hidden items (0x4A7-0x4AF, the last free hidden item flags). The best: Lucky Egg (item chamber), Sacred Ash (hot spring), PP Max (2F crater).
  - Tilesets: `gTileset_MtSilver` (snow, built on General's rock tiles) and `gTileset_MtSilverCave` (silver palettes on Rock Tunnel's tiles).
  - Town map, Fly, respawn and Pokédex areas: three new map sections after `MAPSEC_SPECIAL_AREA`. `InitRegionMap` (src/region_map.c) looked for every section from One Island on in the Sevii lists and would never have stopped, so it now leaves these out. In Nuzlocke Mode, Route 28, Mt. Silver and the cave give one encounter each.
  - Engine fix: `WEATHER_SNOW` never showed snow, because `WaitSnowflakeSprite` (src/field_weather_effects.c) waited on a timer that nothing counted up. No other map uses this weather.
  - Verified in the game (rigged, 2026-12-30): the whole way from the gatehouse to the summit and back on foot; both sides of the guard; the old Route 22 and Route 23 doors of the gatehouse; ice, Waterfall up and down, the hot spring, an item ball and a hidden item; wild battles in grass, cave and by fishing; nurse, respawn after a loss, town map and Fly.
  - Verified by a search over the map data: every item and door can be reached, and no spot traps the player.
  - Nick waits at the summit (15,7), in Red's place, as the user asked 2026-12-30: `TRAINER_NICK_MT_SILVER` (749), with his second portrait. The species are the user's; levels, moves and held items are a first draft (`sParty_ChallengerNickMtSilver`, src/data/trainer_parties.h): Tauros 75, Scizor 75, Walrein 75, Machamp 76, Charizard 76, Metagross 78, above the rival's rematch (L72-75).
    - He asks before the battle, and mentions his Beldum if he was battled in Cerulean. A loss is a normal whiteout, and he can be tried again. Once beaten he stays and only talks; there is no rematch. He uses no items, so Hard Mode needs no exception for him.
    - He is a PKMN TRAINER, not a CHAMPION: for that class the battle text prints the rival's name (src/battle_message.c:2095). `GetBattleBGM` (src/pokemon.c) gives him the Champion's music by trainer ID.
    - His lines leave his past open (SL-1, SL-2).
    - Verified in the game (rigged: warped to the summit): both greetings, no, a win with a party set to L100, a loss, talking again after the win, and after leaving and returning. The loss was one autopilot battle with a party of five at L54-59 that had just beaten the Champion.
  - Battles on the snow maps (upper mountainside and summit) start with hail, as the user asked 2026-12-31: a `WEATHER_SNOW` case in `ABILITYEFFECT_SWITCH_IN_WEATHER` (src/battle_util.c). It lasts the whole battle through the new `B_WEATHER_HAIL_PERMANENT` (include/constants/battle.h); before, all hail ran on a turn counter. Weather from a Pokémon's ability or move replaces it, and it does not come back when that ends, like the other map weathers.
    - Verified in the game (rigged): 15 turns of hail against Nick; Sunny Day and Sand Stream replace it (Sand Stream with a test ROM that gave it to Lapras); a wild battle on the upper mountainside has it, one in the cave does not.
  - Trainers on the way up, as the user asked 2026-12-31 to make the climb harder:
    - `TRAINER_COOLTRAINER_SVEN` (750), Lower Mountainside (13,27), L60-62: Breloom, Manectric, Altaria, Aggron, Milotic.
    - `TRAINER_COOLTRAINER_MIRA` (751), Upper Mountainside (16,23), L65-67, made for the hail: Sneasel, Glalie, Piloswine, Starmie, Lapras.
    - Koichi on 3F (data/scripts/karate_master.inc; was AW-25, done), L70-72. He asks first, so he can be passed.
    - Verified by a search over the map data: Sven and Mira cannot be avoided on the way up, and none of the three blocks the way up or down. Verified in the game (rigged): Sven sees the player from every row, and both speak, battle and talk afterwards.
  - The Pokémon Center is a lodge with three floors, as the user asked 2026-12-31:
    - Outside: 7 tiles wide with three rows of windows (others are 5 wide with one), from General's own building tiles. 15 metatiles were added at the end of `sevii_islands_123` (0x39D-0x3AB).
    - 1F (21x12): the nurse, at (11,2), so `SetWhiteoutRespawnWarpAndHealerNpc` (src/heal_location.c) has a case for this map. 2F (17x14): the healing clerk (Full Restore, Max Potion, Revive, Elixir, Max Repel) and the ball clerk (Ultra, Dusk, Quick, Timer, Dive, Premier, Luxury). 3F: the usual link counters, with the layout and scripts of every other Center's 2F.
    - No Oil, because no floor here is dark (the user wanted it only then, 2026-12-31).
    - The Dive Ball has no bonus anywhere in this game: it asks for `MAP_TYPE_UNDERWATER` (src/battle_script_commands.c), and no map has it. In Gen 4 it also works on Pokémon met by surfing or fishing.
    - Selling Escape Ropes was dropped by the user, and with it an exception that led them to the foot of the mountain. They lead to the last door outdoors, as everywhere.
    - A save made inside an older version of the Center (only in this branch) keeps its old walls until the map is reloaded, and the test tool found no way out. Leave the Center before updating.
    - Verified in the game (rigged): both escalators up and down, both clerks, the link attendant and her first-visit tutorial, healing, respawn after a loss, the exit.
  - New items for the ball clerk: `ITEM_DUSK_BALL` (52) and `ITEM_QUICK_BALL` (53), ¥1,000 each, with their own art.
    - Catch rate as in Gen 4 (`Cmd_handleballthrow`, src/battle_script_commands.c): Dusk x3.5 on maps of type underground (there is no clock, so no bonus at night), Quick x4 on the first turn; otherwise x1.
    - A Pokémon stores its ball in 4 bits, so the two are saved as 13 and 14 (`ItemIdToStoredBall`, src/pokemon.c). Only 15 is left for another ball.
    - Verified in the game (rigged, foes at 1 HP): Dusk in a cave 6 of 6 caught and Quick on turn one 6 of 6; Dusk outdoors 4 of 12 and Quick on turn two 3 of 12, about what x1 gives. Bag, shop, throw, send-out and summary screen show the right ball, also after saving and loading.
    - Not tested: trading such a Pokémon by link.
- Playtest (played, 2026-12-31; three saves from just after the Champion; (local, gitignored) `playtests/2026-12-31-REPORT-mtsilver.md`):
  - Bug found and fixed: the nurse corrupted memory when no other Pokémon Center had been visited since power-on, because the map did not run `CableClub_OnResume`, which resets the Union Room player name. It happened in all three runs, and in none after the fix.
  - Climb: easy. All three teams (L52-62) reached the summit first try with nine wild battles each and nobody fainting. The ice puzzles were solved from the map data.
  - Nick: lost to at L53-66 (8 tries, 5 of them on autopilot), beaten at L68-71 by both teams that got there: Hard Mode with five and no items (20 turns, two left), and Normal Mode with three, 4 Revives and a Full Restore (16 turns, on the last possible hit). His Tauros one-shots teams around L60.
  - Training from the Champion to that level took 6 h of play time with three Pokémon and 11 h with five.
  - No shop near: without Fly, the closest with Revives was Cinnabar, because Victory Road's boulders are back in place. The Center has a shop since.
- Second playtest, with the trainers (played, 2026-12-31; same report). Sven and Mira were fought by the autopilot, Koichi by hand.
  - Sven: beat one team four times at L53-60. Two others won with L54-63, both badly worn. L66-70 beat him without a faint.
  - Mira: beat teams at L54-63 three times. L65-66 won with one of three left, L66-67 with two of five, L68-70 without a faint.
  - Koichi: beaten at L66-67 with two of five left, and at L68-71 with three of five.
  - Not measured: whether the training before Nick is shorter now. The user keeps it as it is (2026-12-31).
- Remaining:
  - The summit battle may change: the user chose Nick "for now" (2026-12-30).
  - Not played: the hot spring, the side rooms and most items; a player who does not know the maps.
- Last updated: 2026-12-31
