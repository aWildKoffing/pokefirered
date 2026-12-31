# Story Line Changes

Long-term narrative/story changes planned for the mod, kept as a summarized reference to pull back on during implementation.

Format per entry:
```
## [SL-N] Title
- Summary: what changes narratively
- Motivation: why, what it serves in the mod's design
- Status: Planned / In progress / Implemented
- Implementation notes: links to relevant PF/AW items once work starts
- Added: YYYY-MM-DD
```

---

## [SL-1] Recurring rival/narrative cast: Brittany, Jer, Nick, Ben, Yang
- Summary: Introduce recurring challenger characters — Brittany (fun rival), Jer (her younger brother), Nick (mysterious ex-champion, older brother to Jer/Brittany), Ben (competitive second rival), Yang — who reappear as challengers throughout the game.
- Motivation: Deepen rivalry/narrative beyond the single canon rival; sets up post-game narrative hooks via Nick.
- Status: In progress
- Implementation notes: SL-2 is an early breadcrumb for Nick's arc. AW-5 tracks the work: Brittany (Viridian Forest), Nick (Cerulean), Ben (Mt Moon) and Yang (Route 19, after Koga) have first encounters. Yang then leaves for the Seafoam Islands. Nick waits at the summit of Mt. Silver after the Elite Four (AW-27), for now; his lines do not explain his past. Jer is not yet implemented. Trainer-ID headroom is resolved by AW-10 (53 IDs free).
- Added: 2026-09-11

## [SL-2] Viridian PC old man hints Nick is a former champion
- Summary: NPC dialogue foreshadows that Nick was once champion.
- Motivation: Early narrative hook for SL-1.
- Status: Planned
- Implementation notes: Depends on SL-1 (Nick's backstory needs to be nailed down before writing real dialogue). As of 2026-12-20, data/maps/ViridianCity_PokemonCenter_1F/text.inc is still vanilla. Nick now appears in Cerulean (AW-5), so this hint should land before that encounter.
- Added: 2026-09-11

## [SL-3] Recurring Rocket Admin: Archer
- Summary: One Rocket Admin follows the player's fight with Team Rocket. Archer guards Giovanni in the Rocket Hideout with a Koffing and a Houndour, returns in Pokémon Tower with a Golbat and a Houndoom, stands between the player and Giovanni at Silph Co. with a full team, and runs the Five Island warehouse after Giovanni is gone.
- Motivation: Give Team Rocket a recurring face besides Giovanni, with a team that grows between battles.
- Status: Implemented
- Implementation notes: AW-12. The other warehouse Admin (`TRAINER_TEAM_ROCKET_ADMIN`, female) is still unnamed.
- Added: 2026-12-23

## [SL-4] The Karate Master leaves his Dojo
- Summary: Beaten by Sabrina's Gym and then by the player, Karate Master Koichi can no longer bear the dishonor of his fallen Dojo. He takes the Hitmon the player did not choose and trains with it in solitude, deep in a cave. When the player finds and beats him again, he feels no dishonor, hands the Hitmon over, and leaves to start his training anew, with his belt left behind.
- Motivation: Makes the second Hitmon obtainable through a strong late battle, and gives the Dojo's story an ending.
- Status: Implemented (the cave is Mt. Silver Cave 3F, since 2026-12-31)
- Implementation notes: data/scripts/karate_master.inc (AW-25, done and removed 2026-12-31).
- Added: 2026-12-29
