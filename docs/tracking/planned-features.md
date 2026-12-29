# Planned Feature Backlog

Features with a clear enough objective to be implemented. Move here from brainstorming.md once scope is defined.

Format per entry:
```
## [PF-N] Title
- Objective: what this achieves, 1-2 sentences
- Priority: High / Med / Low
- Dependencies: other PF/AW items, systems touched
- Added: YYYY-MM-DD
```

---

## [PF-1] Mt Silver post-E4 area
- Objective: Add Mt Silver as a new explorable area unlocked after the Elite Four.
- Priority: Med
- Dependencies: Postgame progression flags
- Added: 2026-09-11

## [PF-2] Cerulean Cave rework
- Objective: Replace current 2-3 floor maze with a deeper multi-level cave, escalating wild Pokémon strength by depth, Flash required for deepest floors, underground water source (Mewtwo habitat justification), and a gated Mt Moon connection unlockable later in the game.
- Priority: Med
- Dependencies: AW-16 (Lantern and Oil, was PF-3; done, closed 2026-12-25). Decided 2026-12-24: Oil lights the Flash-gated floors just as Flash does.
- Added: 2026-09-11

## [PF-9] Review/tweak TM learnsets
- Objective: Review and adjust which Pokémon learn which TMs.
- Priority: Med
- Dependencies: None
- Added: 2026-09-11

## [PF-10] Party leader follows overworld
- Objective: Lead party Pokémon follows the player outside its ball in the overworld.
- Priority: Low
- Dependencies: Overworld sprite/animation system
- Added: 2026-09-11

## [PF-11] Fighting Dojo rematch (other Hitmon)
- Objective: Add a rematch at the Fighting Dojo offering the Hitmon the player didn't originally choose.
- Priority: Low
- Dependencies: None
- Added: 2026-09-11

## [PF-13] Review/tweak/add abilities
- Objective: Audit current abilities, tweak as needed, add new ones.
- Priority: Med
- Dependencies: None
- Added: 2026-09-11

## [PF-18] Make held evolution items obtainable before the post-game
- Objective: Let players find the items that BG-10 made usable (Metal Coat, Dragon Scale, Up-Grade, King's Rock) during the main story, from sources that fit each item.
- Priority: Med
- Dependencies: BG-10 (evolutions from the bag; closed 2026-12-22). AW-7 (wild held items, Celadon Dept. Store stock). Systems: src/data/pokemon/species_info.h, data/maps/CeladonCity_DepartmentStore_4F, a Silph Co. floor map, data/scripts/item_ball_scripts.inc, include/constants/flags.h.
- Spec (user, 2026-12-22):
  - Metal Coat: held by wild Magnemite and Magneton.
  - Dragon Scale: held by wild Seadra and Dratini (Seadra and Dratini were a "maybe").
  - Up-Grade: an item found in Silph Co.
  - Celadon Dept. Store: sells some of these items.
- Notes (verified in code):
  - Wild held items have two slots: `itemCommon` 50%, `itemRare` 5%; setting both to the same item makes it 100% (src/pokemon.c:6068). Magnemite, Seadra and Dratini have both slots empty. Magneton's rare slot already holds Magnet.
  - FireRed locations: Magnemite on Route 10, Rock Tunnel B1F and the Power Plant; Magneton in the Power Plant and Cerulean Cave; Seadra by fishing (Pallet Town, Routes 19-21, Cinnabar, Sevii Islands); Dratini by fishing in the Safari Zone.
  - Dept. Store 4F already sells the evolution stones (scripts.inc:29-34), so it is the natural counter.
  - Prices in src/data/items.json: King's Rock and Metal Coat 100, Dragon Scale and Up-Grade 2100. Raise the first two before selling them; most stones cost 2100.
  - A new Silph Co. item ball needs its own hide flag.
- Open decisions:
  - King's Rock source: not settled. Wild holders or the Dept. Store are both possible.
  - Which items the Dept. Store sells, and at what price.
  - Held-item rates (5% or 50%), and whether Metal Coat replaces Magneton's Magnet or takes its common slot.
  - Which Silph Co. floor gets the Up-Grade.
- Not covered: Deep Sea Tooth and Deep Sea Scale, because Clamperl cannot be obtained either.
- Added: 2026-12-22
