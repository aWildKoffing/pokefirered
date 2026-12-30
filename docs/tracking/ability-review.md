# Ability review (AW-26)

Review of 2026-12-30: this mod against Platinum (species data and battle code of pret/pokeplatinum) and the later games (PokeAPI's ability tables). Only regular ability slots count. Gen 3 has no hidden abilities, so an ability that a species only has as a hidden one was left out.

## Gap to Gen 4

- All 386 species compared. Before this change they had no ability from Gen 4. Gen 4 adds 47 abilities, 34 of them on Gen 1-3 species, always as the second slot.
- Different effects of old abilities: Rough Skin 1/16 here, 1/8 in Platinum; Effect Spore 10% here, 30% in Platinum. Both raised. Sturdy also survives a hit from full HP since Gen 5: added at the user's request (2026-12-30), for 17 species. Static, Flame Body, Poison Point, Cute Charm and Shed Skin are 1 in 3 here and 30% in Platinum: left alone.

## Added

An ability was added if at least one of its species had only an ability that does little in battle.

| Ability | Effect | Species (first ability kept) |
|---|---|---|
| Technician | Moves of 60 power or less x1.5 | Meowth, Persian, Scyther, Scizor, Smeargle, Hitmontop |
| Adaptability | Same-type bonus x2 instead of x1.5 | Eevee |
| Iron Fist | Punching moves x1.2 | Hitmonchan |
| Reckless | Recoil and crash moves x1.2, not Struggle | Hitmonlee |
| Scrappy | Normal and Fighting moves hit Ghosts | Kangaskhan, Miltank |
| Sniper | Critical hits x3 instead of x2 | Horsea, Seadra, Kingdra, Remoraid, Octillery |
| Super Luck | Critical-hit ratio +1 | Murkrow, Absol |
| Tinted Lens | "Not very effective" moves x2 | Venonat, Venomoth, Illumise |
| Filter / Solid Rock | "Super effective" damage x0.75 | Mr. Mime / Camerupt |
| Magic Guard | Only attacks cause damage | Cleffa, Clefairy, Clefable |

The slot is kept on evolution, and an empty second slot would leave the evolved Pokemon without an ability. So Tyrogue, Numel, Vaporeon, Jolteon, Flareon, Espeon and Umbreon have their ability in both slots, as Vibrava and Flygon already did.

Difference from Platinum: there, Magic Guard also prevents full paralysis. Not copied, because Gen 5 removed it.

## Not added

| Ability | Species | Reason |
|---|---|---|
| Poison Heal | Shroomish, Breloom | Good with Toxic Orb, but Effect Spore is decent and the species cannot be obtained yet |
| Skill Link | Shellder, Cloyster | Good and small to add; Shell Armor is decent |
| Download | Porygon, Porygon2 | Good; Trace is decent |
| Dry Skin | Paras, Parasect | Effect Spore is decent, and now stronger |
| Mold Breaker, No Guard, Anger Point | Pinsir; Machop line; Mankey line, Tauros | Current abilities are decent; Mold Breaker touches every check of a defender's ability |
| Quick Feet | Teddiursa, Poochyena lines, Granbull | Worse than the Guts or Intimidate it would replace in half of them |
| Solar Power, Leaf Guard, Hydration, Ice Body, Snow Cloak | Several | Need weather that is rare here |
| Simple | Numel | Large change for a species that cannot be obtained yet |
| Rivalry, Steadfast, Gluttony, Tangled Feet | Several | Little effect |
| Forewarn, Anticipation, Frisk, Stall, Normalize | Several | Information only, or a drawback |

From Gen 5 on, in regular slots:

- Pelipper gets Drizzle and Torkoal Drought (Gen 7). The user decided against it (2026-12-30): their weather lasts the whole battle here.
- Jigglypuff line and Milotic get Competitive (Gen 6). It needs a reaction to every stat drop.
- Wingull gets Hydration, Feebas Oblivious, Koffing line Neutralizing Gas, Shiftry Wind Rider: no gain here. Gengar loses Levitate.

## Still poor

No regular slot in Platinum or later helps these: the Pidgey, Spearow, Zubat, Drowzee, Swinub, Barboach, Snorunt and Skitty lines, Smoochum, Jynx, Dragonite, Sableye, Spinda and Ditto. Any better ability they have is a hidden one.
