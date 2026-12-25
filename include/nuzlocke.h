#ifndef GUARD_NUZLOCKE_H
#define GUARD_NUZLOCKE_H

// Whether a wild Pokémon may be caught under the Nuzlocke rules
enum {
    NUZLOCKE_CATCH_ALLOWED,
    NUZLOCKE_CATCH_AREA_USED, // not allowed: the area's one encounter is already over
    NUZLOCKE_CATCH_DUPLICATE, // allowed: a species caught before uses up the area's encounter only if it is caught again
};

bool8 IsNuzlockeActive(void);
u8 NuzlockeRegisterEncounter(void);
void NuzlockeRegisterCatch(void);
bool8 IsMonDead(struct Pokemon *mon);
void NuzlockeKillFaintedMons(void);
void NuzlockeKillFaintedMonsAfterBattle(void);
void NuzlockeReplaceLostParty(void);
bool8 IsNuzlockeRunOver(void);
bool8 IsMonAtNuzlockeLevelCap(struct Pokemon *mon);
u32 NuzlockeLimitExpGain(struct BoxPokemon *boxMon, u32 exp);

#endif // GUARD_NUZLOCKE_H
