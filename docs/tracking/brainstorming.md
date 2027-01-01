# Brainstorming Backlog

Loose ideas / high-level concepts not yet ready for implementation. Refine in place as discussions progress; promote to planned-features.md once scope is clear.

Format per entry:
```
## [BR-N] Title
- Concept: the core idea, as loosely as it currently exists
- Maturity: Fleeting / Forming / Near-ready
- Open questions: what's still unresolved
- Refinement log:
  - YYYY-MM-DD: note on how the idea evolved
- Added: YYYY-MM-DD
```

---

## [BR-1] More post-E4 content
- Concept: Additional postgame activities for battling/exploring with high-level teams — e.g. SS Anne returns with strong trainers from "another region" (narrative hook), possibly ferrying player to new islands for rare catches/battles.
- Maturity: Fleeting
- Open questions: What else belongs in postgame beyond this; how "another region" ties into existing lore; island content scope.
- Refinement log:
  - 2026-09-11: Initial concept captured.
- Added: 2026-09-11

## [BR-2] New TM list definition
- Concept: Define which new TMs to add to the game.
- Maturity: Fleeting
- Open questions: Which moves/TMs, sourced from which gens, how it affects learnset balance (ties to PF-9).
- Refinement log:
  - 2026-09-11: Initial concept captured.
- Added: 2026-09-11

## [BR-3] Skill tree / "class abilities" RP system
- Concept: Player earns skill points across tracks tied to playstyle and spends them on perks. Tracks so far:
  - Catcher — catch/throw count → better ball odds, ball recovery chance
  - Professor — Dex entries/evolutions → TBD
  - Economy — money spent/earned → shop discounts, sell bonus, black market unlock
  - Hiker — steps/cave floors → lantern efficiency, longer repels, high-level sandstorm immunity
  - Healer — healing items used → out-of-battle status recovery chance, item-save chance
  - Social — NPCs talked to → occasional gifts
  - Tinkerer — TM use → chance to not consume TM on use
  - Trainer — battles fought (win or lose) → non-power perks (TBD)
  - Collector — overworld item pickups → TBD perks
  - Breeder — Day Care / egg hatching → hatch-step reduction (convenience). Scoped to the native FRLG Route 5 Day Care, so no new engine work is needed.
  - Nurse — TBD (a numbering bug was flagged on this entry earlier). Overlaps Healer (confirmed 2026-12-20); consolidation pending.
  - Dropped: Fisher, Gardener, Naturalist (see refinement log)
- Design rules (locked):
  - All perks must be economy, resource-conservation, or QoL levers only. No perk may affect battle math or outcomes (no crit rate, stat boosts, guaranteed survival, etc.). This is a hard constraint.
  - Egg-move inheritance is ruled out as power-adjacent.
  - Point costs per track are out of scope until further notice.
  - Catch-rate perks (e.g. Catcher's better ball odds) do NOT violate the no-battle-power rule.
- Maturity: Forming
- Open questions: Point earn rates/curves, whether tracks are mutually exclusive or all progress simultaneously, UI for the skill tree, balance impact on econ/exploration systems, "Professor" track skills undefined, perks for Trainer/Collector/Nurse undefined, how to consolidate Healer and Nurse. Track list not yet pruned — refine later.
- Refinement log:
  - 2026-09-11: Initial concept with 5 tracks captured.
  - 2026-09-11: Added Social, Tinkerer, Naturalist, Fisher, Gardener tracks. Naturalist likely overlaps with Fisher/Gardener — flagged for consolidation.
  - 2026-10: Added Trainer, Collector, Breeder, Nurse. Dropped Fisher, Gardener, Naturalist (deliberate, which resolves the Naturalist overlap). Locked the no-battle-power rule. Ruled out egg-move inheritance. Point costs deferred.
  - 2026-12-20: All remaining tracks (Catcher, Professor, Economy, Hiker, Healer, Social, Tinkerer, Trainer, Collector, Breeder, Nurse) kept for now. Pruning and refinement deferred.
  - 2026-12-20: Healer and Nurse confirmed to overlap (consolidation TBD). Catch-rate perks ruled compliant with the no-battle-power rule.
- Added: 2026-09-11

## [BR-4] Wild encounter table expansion — continue past early game
- Concept: Continue expanding wild encounter tables to mix in Johto species and raise overall diversity per area. Related to AW-7 (early-game rebalance).
- Maturity: Forming (in progress)
- Code state (dev at 8f19d8e36 vs vanilla `src/data/wild_encounters.json` at origin/master 4f5fe2a, FireRed tables):
  - Touched (land only), 36 tables, typically 3-6 → 8-12 species including 1-7 Johto: Route 1-11, 22, 24, 25, Viridian Forest, Mt Moon 1F/B1F/B2F, Diglett's Cave B1F, Rock Tunnel 1F/B1F, Power Plant, Pokémon Tower 3F-7F, and since 519942484 (PR 4) Route 12-18 and 21 North/South.
  - Levels of the newest tables, raised on 2026-12-24 (AW-7): Route 12 L25-32, Route 13 L30-34, Route 14 L31-35, Route 15 L32-36, Route 16 L25-29, Route 17 L32-36, Route 18 L32-37; Route 21 L36-39 (vanilla: L22-30 on 12-15, L18-25 on 16, L20-29 on 17-18, L17-28 on 21). Not balance-tested.
  - Light pass only: Pokémon Tower 3F-7F went 3 → 5 species each (+2 Johto ghosts/darks). Power Plant species expanded, levels raised from L22-35 to L30-43 (AW-7).
  - Untouched — land: Route 23, Victory Road, Mt Ember, all Sevii Islands. Levels raised but species still vanilla: Safari Zone (all 4), Seafoam Islands (L30-44), Pokémon Mansion (L34-45).
  - Water: surfing and fishing species and levels revised for the Kanto routes and cities (PR 35). Levels on Routes 12-13, in Fuchsia and in the Safari Zone then raised to follow the grass (AW-7); Safari Zone water species are still vanilla. Routes 19-21, Pallet and Cinnabar raised by 6 levels, and Seafoam B3F-B4F raised with vanilla species (AW-7). Untouched: Route 23, all Sevii Islands, and every rock smash table outside Cerulean Cave. Cerulean Cave is done (land, water and rock smash, AW-27).
  - LeafGreen: only `sRoute5_LeafGreen` differs from vanilla. Every other LG table is vanilla.
- Concrete starting point: the remaining land tables in story order: Safari Zone → Seafoam Islands → Pokémon Mansion → Route 23 → Victory Road. Then the untouched water tables and a rock smash pass.
- Open questions: Do LeafGreen tables matter (FR-only build?), and if not, should the stray LG Route 5 edit be reverted? Is the Pokémon Tower's narrow pool intentional (theme) or unfinished?
- Refinement log:
  - 2026-12-20: Captured; touched/untouched inventory derived from the vanilla vs current JSON diff.
  - 2026-12-22: Inventory refreshed after the phase 1 grass rework (519942484).
  - 2026-12-24: Route 12-18 levels settled: raised to keep vanilla's gap below the route trainers (AW-7).
  - 2026-12-24: Water inventory refreshed after PR 35.
  - 2026-12-24: Levels after Koga raised together with the trainers there (AW-7).
- Added: 2026-12-20

## [BR-5] Trainer battle revision + level/XP curve analysis
- Concept: Revise trainer parties along the critical path and tune them against a target level/XP curve, comparing vanilla against the revision segment by segment. Vanilla XP curve analysis is being done separately (another model). Related to AW-6 (gym rules) and AW-7.
- Maturity: Forming (in progress)
- Code / data state:
  - `xp-difficulty-curves/` in the repo: segment-00 (Pallet → Pewter) and segment-01 (Pewter → Cerulean) have vanilla/new party files plus XP comparison plots. segment-02 (Cerulean → Vermilion) has only Misty's vanilla/new party.
  - `src/data/trainer_parties.h` vs vanilla: 98 parties changed, 27 added (24 per-starter rival variants + Brittany/Nick/Ben). Changed route trainers cluster in Viridian Forest → Route 3 → Mt Moon → Route 24/25 → Cerulean → SS Anne (Sailors/Gentlemen). All 8 gym leaders, Giovanni (both), and all 4 Elite Four were revised on the gym-leaders branch *before* the curve work, so post-Misty leaders likely aren't calibrated to the new curve.
  - Anomaly: `sParty_AquaLeader` (unused RS leftover) differs from vanilla. Check whether that's intentional.
- Concrete starting point: segment-02 (Cerulean → Vermilion): Route 5/6 trainers, SS Anne, Lt. Surge. SS Anne parties are already edited, but there is no curve artifact for them yet.
- Open questions: Target curve shape (where the player should sit relative to each gym leader). Whether gym leader levels should be re-derived from the curve rather than kept from the earlier gym-leaders pass. Interaction with PF-6 level caps.
- Refinement log:
  - 2026-12-20: Captured; state derived from the repo diff and the `xp-difficulty-curves/` folder.
- Added: 2026-12-20

## [BR-6] Harder Victory Road and a stronger League
- Concept: Reimagine Victory Road with trainers that are really hard, and raise the Elite 4 and the first Champion battle, ideally to the mid or late 60s. Related to AW-7.
- Maturity: Fleeting
- Current state: the first Champion's ace is L63, the Elite 4's L54-60, Victory Road trainers average L43, Giovanni L55 since AW-7.
- Open questions: How the player gets to the 60s. A party of four leaves Blaine at about L51 in the xp_curve model, L52 to L60 takes about 310,000 exp for the four, and Victory Road gives about 63,000 today, so harder trainers there will not be enough alone. Whether the player should be close to the Champion's level at all. What Victory Road should look like.
- Refinement log:
  - 2026-12-24: Captured from the user while setting the levels of Blaine and Giovanni.
- Added: 2026-12-24
