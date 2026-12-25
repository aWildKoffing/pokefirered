#include "global.h"
#include "battle.h"
#include "event_data.h"
#include "field_specials.h"
#include "mail_data.h"
#include "nuzlocke.h"
#include "overworld.h"
#include "pokedex.h"
#include "pokemon.h"
#include "pokemon_storage_system.h"
#include "constants/region_map_sections.h"

STATIC_ASSERT(MAPSEC_NONE - KANTO_MAPSEC_START <= sizeof(((struct SaveBlock1 *)0)->nuzlockeAreasUsed) * 8, NuzlockeAreasFreeSpace);

// The rules start with the Pokédex, because Prof. Oak hands out the first Poké Balls with it.
bool8 IsNuzlockeActive(void)
{
    return FlagGet(FLAG_SYS_NUZLOCKE_MODE) && FlagGet(FLAG_SYS_POKEDEX_GET);
}

static u8 GetNuzlockeArea(void)
{
    return GetCurrentRegionMapSectionId() - KANTO_MAPSEC_START;
}

static void SetNuzlockeAreaUsed(u8 area)
{
    gSaveBlock1Ptr->nuzlockeAreasUsed[area / 8] |= 1 << (area % 8);
}

// Called once at the start of every battle. An area is what the summary screen shows as the
// place where a Pokémon was met, so the floors of a dungeon usually share one encounter.
u8 NuzlockeRegisterEncounter(void)
{
    u8 area;
    u16 species;

    if (!IsNuzlockeActive())
        return NUZLOCKE_CATCH_ALLOWED;

    // Ghosts can't be identified or caught, so they don't count as an encounter.
    if (gBattleTypeFlags & (BATTLE_TYPE_LINK | BATTLE_TYPE_TRAINER | BATTLE_TYPE_OLD_MAN_TUTORIAL | BATTLE_TYPE_POKEDUDE | BATTLE_TYPE_GHOST))
        return NUZLOCKE_CATCH_ALLOWED;

    // Shiny Pokémon can always be caught, and never use up an area.
    if (IsMonShiny(&gEnemyParty[0]))
        return NUZLOCKE_CATCH_ALLOWED;

    area = GetNuzlockeArea();
    if (area >= MAPSEC_NONE - KANTO_MAPSEC_START)
        return NUZLOCKE_CATCH_ALLOWED;

    if (gSaveBlock1Ptr->nuzlockeAreasUsed[area / 8] & (1 << (area % 8)))
        return NUZLOCKE_CATCH_AREA_USED;

    species = GetMonData(&gEnemyParty[0], MON_DATA_SPECIES, NULL);
    if (GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_GET_CAUGHT))
        return NUZLOCKE_CATCH_DUPLICATE;

    SetNuzlockeAreaUsed(area);
    return NUZLOCKE_CATCH_ALLOWED;
}

// Any other Pokémon that can be caught has used up its area already, or never does.
void NuzlockeRegisterCatch(void)
{
    if (gBattleScripting.nuzlockeCatch == NUZLOCKE_CATCH_DUPLICATE)
        SetNuzlockeAreaUsed(GetNuzlockeArea());
}

bool8 IsMonDead(struct Pokemon *mon)
{
    return mon->box.isDead;
}

static bool8 IsPartyMonUsable(struct Pokemon *mon)
{
    u16 species = GetMonData(mon, MON_DATA_SPECIES_OR_EGG, NULL);

    return species != SPECIES_NONE && species != SPECIES_EGG && GetMonData(mon, MON_DATA_HP, NULL) != 0;
}

// A dead Pokémon stays at 0 HP for good: see HealPlayerParty, PokemonUseItemEffects and BoxMonToMon.
void NuzlockeKillFaintedMons(void)
{
    u8 i;
    u16 species;

    if (!IsNuzlockeActive())
        return;

    for (i = 0; i < PARTY_SIZE; i++)
    {
        species = GetMonData(&gPlayerParty[i], MON_DATA_SPECIES_OR_EGG, NULL);
        if (species != SPECIES_NONE && species != SPECIES_EGG && GetMonData(&gPlayerParty[i], MON_DATA_HP, NULL) == 0)
            gPlayerParty[i].box.isDead = TRUE;
    }
}

void NuzlockeKillFaintedMonsAfterBattle(void)
{
    // Fainting has no consequences in these battles.
    if (gBattleTypeFlags & (BATTLE_TYPE_LINK | BATTLE_TYPE_BATTLE_TOWER | BATTLE_TYPE_EREADER_TRAINER | BATTLE_TYPE_TRAINER_TOWER
                          | BATTLE_TYPE_OLD_MAN_TUTORIAL | BATTLE_TYPE_POKEDUDE))
        return;

    NuzlockeKillFaintedMons();
}

// After a whiteout the whole party is dead. Swap its first member with the first living
// Pokémon in the PC, so that the player can go on with the ones that are left.
void NuzlockeReplaceLostParty(void)
{
    u8 boxId, boxPosition;
    struct BoxPokemon *boxMon;
    struct Pokemon mon;

    if (!IsNuzlockeRunOver())
        return;

    for (boxId = 0; boxId < TOTAL_BOXES_COUNT; boxId++)
    {
        for (boxPosition = 0; boxPosition < IN_BOX_COUNT; boxPosition++)
        {
            boxMon = GetBoxedMonPtr(boxId, boxPosition);
            if (boxMon->isDead
             || GetBoxMonData(boxMon, MON_DATA_SPECIES, NULL) == SPECIES_NONE
             || GetBoxMonData(boxMon, MON_DATA_IS_EGG, NULL))
                continue;

            // The PC can't hold mail
            if (MonHasMail(&gPlayerParty[0]))
                TakeMailFromMon(&gPlayerParty[0]);

            BoxMonToMon(boxMon, &mon);
            *boxMon = gPlayerParty[0].box;
            gPlayerParty[0] = mon;
            return;
        }
    }
}

// TRUE if no Pokémon in the party can battle. After NuzlockeReplaceLostParty, that means none is left in the PC either.
bool8 IsNuzlockeRunOver(void)
{
    u8 i;

    if (!IsNuzlockeActive())
        return FALSE;

    for (i = 0; i < PARTY_SIZE; i++)
    {
        if (IsPartyMonUsable(&gPlayerParty[i]))
            return FALSE;
    }
    return TRUE;
}

// Outside the Gyms, Pokémon stop gaining experience at the next Gym's level cap. Otherwise the few
// that are left would soon be too strong to be let in, with nothing else to raise (see ScrCmd_checkgymlevelcap).
bool8 IsMonAtNuzlockeLevelCap(struct Pokemon *mon)
{
    return IsNuzlockeActive() && GetMonData(mon, MON_DATA_LEVEL, NULL) >= GetNextGymLevelCap();
}

// Cuts a gain of experience down to what is missing to reach the level cap.
u32 NuzlockeLimitExpGain(struct BoxPokemon *boxMon, u32 exp)
{
    u32 current, limit;

    if (!IsNuzlockeActive())
        return exp;

    current = GetBoxMonData(boxMon, MON_DATA_EXP, NULL);
    limit = gExperienceTables[gSpeciesInfo[GetBoxMonData(boxMon, MON_DATA_SPECIES, NULL)].growthRate][GetNextGymLevelCap()];
    if (current >= limit)
        return 0;
    return min(exp, limit - current);
}
