# Held item locations

Plan for AW-23: where the player gets the 32 held items added in AW-22. Status: first draft (2026-12-25), only the Expert Belt implemented (AW-25). Every other place below is a proposal until the user approves it.

The current state described here was checked in the source at 0dad2bd1c. How well the plan plays is a hypothesis until it is tested.

## Rules used

1. **Strength decides the time.** Small or situational effects come early, the 10% boosts after Erika, and the strongest items (Choice Scarf and Specs, Expert Belt, Focus Sash, Life Orb) around Koga or later.
2. **One main source per item**, chosen to fit the item. A second source only where the first one is too rare.
3. **Nothing that can be missed for good.** Gifts wait if the bag is full, and stay available later.
4. **Focus Sash is never sold during the story.** Buying it freely would take the danger out of Hard Mode and Nuzlocke Mode.
5. **Wild holders keep Platinum's low prices** (200 or less), so that Thief (TM46, Mt. Moon B2F) is no way to earn money.
6. **Shop prices are far above Platinum's.** In the AW-14 playtest one run had ¥23,000 before Erika and ¥51,000 before Koga, and both runs had ¥68,000-102,000 before Sabrina. At Platinum's ¥200 everything on the counter would be free.

## Overview in story order

| When | Place | Item | How |
|---|---|---|---|
| Before Misty | Route 24 (also 12, 21 South) | Wide Lens | wild Yanma |
| Before Misty | Route 24 (also 5 and 12) | Big Root | wild Oddish, Gloom |
| Before Surge | Route 6 (also Viridian Forest) | Sticky Barb | wild Pineco |
| Before Surge | Route 25 with the Old Rod; later Routes 11, 13, 19 | Grip Claw | wild Krabby |
| Before Surge | Vermilion City | Iron Ball | gift |
| Before Surge | Diglett's Cave B1F | Light Clay | item ball |
| First visit to Celadon | Celadon Dept. Store 4F | Power Herb, Zoom Lens, six Power items | shop |
| 4 badges | Celadon Dept. Store 4F | Muscle Band, Wise Glasses, Wide Lens | shop |
| Erika to Koga | Route 12 (also 6, 13 by fishing) | Lagging Tail | wild Slowpoke |
| Erika to Koga | Route 12 | Damp Rock | item ball |
| Erika to Koga | Routes 13-15 (also Safari Zone) | Shed Shell | wild Venonat |
| Erika to Koga | Routes 11, 13-15, Pokémon Mansion B1F | Quick Powder | wild Ditto |
| Fuchsia | Safari Zone and Fuchsia City | Destiny Knot | gift, small errand |
| After Koga | Fuchsia City | Toxic Orb | gift |
| After Koga | Celadon Dept. Store 4F | Choice Scarf | shop |
| Saffron* | Silph Co. 9F | Focus Sash (first) | item ball |
| Saffron* | Silph Co. 10F | Choice Specs | gift |
| Before Blaine | Seafoam Islands B3F | Icy Rock | item ball |
| Before Blaine | Cinnabar Island | Heat Rock | hidden item |
| Before Blaine | Pokémon Mansion 3F | Flame Orb | item ball |
| Before Blaine | Cinnabar Lab, research room | Metronome | gift |
| 8 badges | Victory Road 2F | Smooth Rock | item ball |
| 8 badges | Victory Road 1F | Focus Sash (second) | item ball |
| 8 badges | Victory Road 3F | Life Orb | item ball |
| Post-game (temporarily Diglett's Cave B1F) | Rematch with Karate Master Koichi | Expert Belt | item ball |

\* The Dojo and Silph Co. can be done before Koga (AW-7). Their trainers average L39-41, about the level of the Fuchsia Gym, so a player who gets these items early has earned them. If that is too early, the Specs can wait for `FLAG_DEFEATED_KOGA`.

That is all 32: 7 wild, 5 gifts, 9 pickups (Focus Sash twice, so 10 item balls or hidden items) and 11 from the shop.

## Wild Pokémon

A species has a common slot (50%) and a rare slot (5%), set in src/data/pokemon/species_info.h and rolled in `SetWildMonHeldItem` (src/pokemon.c:6189). Apart from Ditto, all species below have both slots empty today. "Per encounter" is the chance that the next wild Pokémon there is this species and holds the item.

| Item | Holder | Slot | Best places (chance per encounter) | Why |
|---|---|---|---|---|
| Quick Powder | Ditto (keeps Metal Powder at 5%) | 50% | Route 14 and Mansion B1F 1 in 20; Routes 13 and 15 1 in 40 | same as Platinum |
| Lagging Tail | Slowpoke | 50% | Route 12 grass 1 in 10; Route 6 Super Rod 1 in 5 | Platinum's holder, there at 5% |
| Sticky Barb | Pineco | 50% | Route 6 1 in 20; Viridian Forest 1 in 50 | spiny; Platinum's Cacnea does not appear in FireRed |
| Grip Claw | Krabby | 5% | Route 25 Old Rod 1 in 67; Routes 13, 19 and 25 Good Rod 1 in 33 | pincers; it learns Vice Grip at L12 |
| Shed Shell | Venonat | 5% | Route 15 1 in 67; Route 14 1 in 100 | Platinum gives it to Venomoth, whose rare slot holds Silver Powder here |
| Big Root | Oddish and Gloom | 5% | Route 12 1 in 100; Routes 5 and 24 1 in 200 | a root Pokémon that learns Absorb |
| Wide Lens | Yanma | 5% | Routes 12 and 24 1 in 200 | Platinum's holder |

- The three items at 50% are weak or harmful to the holder, so making the player hunt for them would be tedious rather than rewarding.
- Wide Lens is the only useful one that is really rare, so the shop sells it too.
- In Nuzlocke Mode only the first encounter of an area can be caught. These items then come mostly from Thief.
- PF-18 wants to use the slots of Magnemite, Magneton, Seadra and Dratini. None of them is used here.

## Gifts

Each needs its own "received" flag, and follows Nick's gifts in Cerulean for a full bag (data/maps/CeruleanCity/scripts.inc:383).

| Item | Who and where | Condition | Idea |
|---|---|---|---|
| Iron Ball | The landowner in Vermilion, whose Machop stamps the ground flat, (36,10), `VermilionCity_EventScript_OldMan2` | none | He used it to weigh Machop down, but Machop no longer needs it |
| Destiny Knot | Erik in Fuchsia, (37,17), `FuchsiaCity_EventScript_Erik` | talk to Sara first, in the rest house of the Safari Zone Center | The two are looking for each other. Tell Erik where she is and he gives the red string he bought for her |
| Toxic Orb | Koga's daughter in Fuchsia, (40,6), `FuchsiaCity_EventScript_Lass` | Koga beaten | She trains with poison. She is hidden until the post-game today (`FLAG_HIDE_POSTGAME_GOSSIPERS`), so that hide flag has to go. She also adds a Fame Checker entry, which would then come earlier |
| Choice Specs | The frightened worker on Silph Co. 10F, (10,17), `SilphCo_10F_EventScript_WorkerF` | Rockets gone (`VAR_MAP_SCENE_SILPH_CO_11F` 1 or more; the script already checks it) | She asks the player to keep her crying a secret, and gives the prototype glasses as thanks |
| Metronome | The Metronome tutor in the Cinnabar Lab, (5,4), `EventScript_MetronomeTutor` | none, also if the player turns the move down | "That's the sound of a METRONOME" |

## Item balls and hidden items

A new item ball needs an object in map.json, a `finditem` script in data/scripts/item_ball_scripts.inc and a hide flag. No map used here has more than 13 of its 64 objects. Exact tiles are chosen when implementing, off the main path.

| Item | Map | Type | Why |
|---|---|---|---|
| Light Clay | Diglett's Cave B1F | item ball | The cave has no items at all today, and clay comes from the ground |
| Damp Rock | Route 12 | item ball | On the long pier, one route group before Rain Dance (TM18, Route 15) |
| Focus Sash (first) | Silph Co. 9F | item ball | The floor has only hidden items. The rival, Archer and Giovanni wait in the same building |
| Icy Rock | Seafoam Islands B3F | item ball | Has only a hidden Nugget. A reward for solving the boulders |
| Heat Rock | Cinnabar Island | hidden | The volcanic island has no pickup outdoors |
| Flame Orb | Pokémon Mansion 3F | item ball | Burnt building, before the Fire gym |
| Smooth Rock | Victory Road 2F | item ball | Near Sandstorm (TM37 at (14,13)) |
| Focus Sash (second) | Victory Road 1F | item ball | A last one for the League |
| Life Orb | Victory Road 3F | item ball | The strongest item in the plan, so as late as possible |
| Expert Belt | Where Karate Master Koichi stood | item ball | **Implemented** (user, 2026-12-30; AW-25). He leaves it behind after his rematch. If he is moved to another map, it moves too |

- Flags: more than 600 flags are still unnamed in include/constants/flags.h, and the last hidden item uses number 190 of its block. Which ones to use is settled when implementing. No change to the save layout is needed.
- BR-6 may rebuild Victory Road. The three items there would move with it.

## Shop: held item counter in the Celadon Dept. Store

A second clerk on 4F, behind the same counter as the stone clerk (3,13), for example at (5,13), which is free and has the same counter in front of it. The badge tiers of the TM clerk on 2F can be copied (data/maps/CeladonCity_DepartmentStore_2F/scripts.inc:48). For Choice Scarf there is already a rule "listed, but not sold until Koga is beaten" (`IsItemOutOfStock`, src/shop.c:873).

| From | Item | Price now | Proposed price |
|---|---|---|---|
| first visit | Power Herb (used up) | 100 | 1,500 |
| first visit | Zoom Lens | 200 | 4,000 |
| first visit | Power Weight, Bracer, Belt, Anklet, Lens, Band | 3,000 | 5,000 |
| 4 badges | Wide Lens | 200 | 6,000 |
| 4 badges | Muscle Band | 200 | 10,000 |
| 4 badges | Wise Glasses | 200 | 10,000 |
| Koga beaten | Choice Scarf | 200 | 30,000 |

- For comparison: a vitamin costs 9,800, a Moon Stone 1,900 and a type booster 1,000 coins in the Game Corner (¥16,000-20,000).
- Muscle Band and Wise Glasses give 10% on all moves of one category, and the type boosters 20% on one type since AW-22, so a similar price seems right.
- A price in items.json also sets the selling price (half). Wide Lens at 6,000 therefore sells for 3,000. Wild Yanma are rare enough for that, but it is the one exception to rule 5.
- The counter would also suit the evolution items of PF-18.

## Decisions for the user

1. **Prices**, above all Choice Scarf (30,000), Muscle Band and Wise Glasses (10,000 each).
2. **Life Orb in Victory Road**, or earlier? The Power Plant is the alternative: optional, needs Surf, and gives two or three gyms to enjoy it.
3. **Focus Sash**: exactly two in the story, or more?
4. **Choice Band** has no source in the story either, only the Trainer Tower on Seven Island. Sell it next to Choice Scarf for the same price? It is not one of the 32, so it is not in the table.
5. **Koga's daughter** visible from the start, giving the Toxic Orb after Koga?
6. **50% slots** for Quick Powder, Lagging Tail and Sticky Barb, or 5% as Platinum has for the last two?
7. **PF-18 in the same go?** It touches the same shop counter, the same species file and Silph Co.

## Implementation order

1. Wild holders: data only, no new flags.
2. Shop counter and prices.
3. Item balls and the hidden item.
4. Gifts: the most work, because each needs new dialogue. The texts go to the user for review.

After each step: `make`, then check in the emulator that every item can be got once, that a full bag loses nothing, and that nothing appears before its time. Then a playtest from a save before Celadon, to see what is bought and how Koga, Sabrina and the Elite Four change.

## Not covered

- Second copies after the Elite Four. The Sevii Islands and Cerulean Cave are free for that, and the Trainer Tower shop could sell Focus Sash.
- Items for enemy trainers. None holds a new item. That would be the other half of the balance, for BR-5.
- White Herb, Mental Herb and Bright Powder (only prizes of the Trainer Tower; Mental Herb is also in the slot of Slowbro, which never appears in the wild) and Shell Bell (no source found).
