// Parties the rival uses instead of his gTrainers party when the starters came from Johto or Hoenn.
// Each battle keeps one trainer ID per rival starter type. Scripts pick it with VAR_STARTER_MON,
// and GetTrainerParty then picks the party here with VAR_STARTER_SET.
// A battle or party that is missing here falls back to the Kanto party in gTrainers.
const struct RivalPartyVariants gRivalPartyVariants[] = {
    {
        .trainerId = TRAINER_RIVAL_OAKS_LAB_SQUIRTLE,
        .johto = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalOaksLabTotodile) },
        .hoenn = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalOaksLabMudkip) },
    },
    {
        .trainerId = TRAINER_RIVAL_OAKS_LAB_BULBASAUR,
        .johto = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalOaksLabChikorita) },
        .hoenn = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalOaksLabTreecko) },
    },
    {
        .trainerId = TRAINER_RIVAL_OAKS_LAB_CHARMANDER,
        .johto = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalOaksLabCyndaquil) },
        .hoenn = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalOaksLabTorchic) },
    },
    {
        .trainerId = TRAINER_RIVAL_ROUTE22_EARLY_SQUIRTLE,
        .johto = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalRoute22EarlyTotodile) },
        .hoenn = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalRoute22EarlyMudkip) },
    },
    {
        .trainerId = TRAINER_RIVAL_ROUTE22_EARLY_BULBASAUR,
        .johto = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalRoute22EarlyChikorita) },
        .hoenn = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalRoute22EarlyTreecko) },
    },
    {
        .trainerId = TRAINER_RIVAL_ROUTE22_EARLY_CHARMANDER,
        .johto = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalRoute22EarlyCyndaquil) },
        .hoenn = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalRoute22EarlyTorchic) },
    },
    {
        .trainerId = TRAINER_RIVAL_CERULEAN_SQUIRTLE,
        .johto = { .party = NO_ITEM_CUSTOM_MOVES(sParty_RivalCeruleanTotodile) },
        .hoenn = { .party = NO_ITEM_CUSTOM_MOVES(sParty_RivalCeruleanMudkip) },
    },
    {
        .trainerId = TRAINER_RIVAL_CERULEAN_BULBASAUR,
        .johto = { .party = NO_ITEM_CUSTOM_MOVES(sParty_RivalCeruleanChikorita) },
        .hoenn = { .party = NO_ITEM_CUSTOM_MOVES(sParty_RivalCeruleanTreecko) },
    },
    {
        .trainerId = TRAINER_RIVAL_CERULEAN_CHARMANDER,
        .johto = { .party = NO_ITEM_CUSTOM_MOVES(sParty_RivalCeruleanCyndaquil) },
        .hoenn = { .party = NO_ITEM_CUSTOM_MOVES(sParty_RivalCeruleanTorchic) },
    },
    {
        .trainerId = TRAINER_RIVAL_SS_ANNE_SQUIRTLE,
        .johto = { .party = NO_ITEM_CUSTOM_MOVES(sParty_RivalSsAnneTotodile) },
        .hoenn = { .party = NO_ITEM_CUSTOM_MOVES(sParty_RivalSsAnneMudkip) },
    },
    {
        .trainerId = TRAINER_RIVAL_SS_ANNE_BULBASAUR,
        .johto = { .party = NO_ITEM_CUSTOM_MOVES(sParty_RivalSsAnneChikorita) },
        .hoenn = { .party = NO_ITEM_CUSTOM_MOVES(sParty_RivalSsAnneTreecko) },
    },
    {
        .trainerId = TRAINER_RIVAL_SS_ANNE_CHARMANDER,
        .johto = { .party = NO_ITEM_CUSTOM_MOVES(sParty_RivalSsAnneCyndaquil) },
        .hoenn = { .party = NO_ITEM_CUSTOM_MOVES(sParty_RivalSsAnneTorchic) },
    },
    {
        .trainerId = TRAINER_RIVAL_POKEMON_TOWER_SQUIRTLE,
        .johto = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalPokemonTowerTotodile) },
        .hoenn = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalPokemonTowerMudkip) },
    },
    {
        .trainerId = TRAINER_RIVAL_POKEMON_TOWER_BULBASAUR,
        .johto = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalPokemonTowerChikorita) },
        .hoenn = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalPokemonTowerTreecko) },
    },
    {
        .trainerId = TRAINER_RIVAL_POKEMON_TOWER_CHARMANDER,
        .johto = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalPokemonTowerCyndaquil) },
        .hoenn = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalPokemonTowerTorchic) },
    },
    {
        .trainerId = TRAINER_RIVAL_SILPH_SQUIRTLE,
        .johto = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalSilphTotodile) },
        .hoenn = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalSilphMudkip) },
    },
    {
        .trainerId = TRAINER_RIVAL_SILPH_BULBASAUR,
        .johto = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalSilphChikorita) },
        .hoenn = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalSilphTreecko) },
    },
    {
        .trainerId = TRAINER_RIVAL_SILPH_CHARMANDER,
        .johto = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalSilphCyndaquil) },
        .hoenn = { .party = NO_ITEM_DEFAULT_MOVES(sParty_RivalSilphTorchic) },
    },
    {
        .trainerId = TRAINER_RIVAL_ROUTE22_LATE_SQUIRTLE,
        .johto = { .party = NO_ITEM_CUSTOM_MOVES(sParty_RivalRoute22LateTotodile) },
        .hoenn = { .party = NO_ITEM_CUSTOM_MOVES(sParty_RivalRoute22LateMudkip) },
    },
    {
        .trainerId = TRAINER_RIVAL_ROUTE22_LATE_BULBASAUR,
        .johto = { .party = NO_ITEM_CUSTOM_MOVES(sParty_RivalRoute22LateChikorita) },
        .hoenn = { .party = NO_ITEM_CUSTOM_MOVES(sParty_RivalRoute22LateTreecko) },
    },
    {
        .trainerId = TRAINER_RIVAL_ROUTE22_LATE_CHARMANDER,
        .johto = { .party = NO_ITEM_CUSTOM_MOVES(sParty_RivalRoute22LateCyndaquil) },
        .hoenn = { .party = NO_ITEM_CUSTOM_MOVES(sParty_RivalRoute22LateTorchic) },
    },
    {
        .trainerId = TRAINER_CHAMPION_FIRST_SQUIRTLE,
        .johto = { .party = ITEM_CUSTOM_MOVES(sParty_ChampionFirstTotodile) },
        .hoenn = { .party = ITEM_CUSTOM_MOVES(sParty_ChampionFirstMudkip) },
    },
    {
        .trainerId = TRAINER_CHAMPION_FIRST_BULBASAUR,
        .johto = { .party = ITEM_CUSTOM_MOVES(sParty_ChampionFirstChikorita) },
        .hoenn = { .party = ITEM_CUSTOM_MOVES(sParty_ChampionFirstTreecko) },
    },
    {
        .trainerId = TRAINER_CHAMPION_FIRST_CHARMANDER,
        .johto = { .party = ITEM_CUSTOM_MOVES(sParty_ChampionFirstCyndaquil) },
        .hoenn = { .party = ITEM_CUSTOM_MOVES(sParty_ChampionFirstTorchic) },
    },
    {
        .trainerId = TRAINER_CHAMPION_REMATCH_SQUIRTLE,
        .johto = { .party = ITEM_CUSTOM_MOVES(sParty_ChampionRematchTotodile) },
        .hoenn = { .party = ITEM_CUSTOM_MOVES(sParty_ChampionRematchMudkip) },
    },
    {
        .trainerId = TRAINER_CHAMPION_REMATCH_BULBASAUR,
        .johto = { .party = ITEM_CUSTOM_MOVES(sParty_ChampionRematchChikorita) },
        .hoenn = { .party = ITEM_CUSTOM_MOVES(sParty_ChampionRematchTreecko) },
    },
    {
        .trainerId = TRAINER_CHAMPION_REMATCH_CHARMANDER,
        .johto = { .party = ITEM_CUSTOM_MOVES(sParty_ChampionRematchCyndaquil) },
        .hoenn = { .party = ITEM_CUSTOM_MOVES(sParty_ChampionRematchTorchic) },
    },
    { .trainerId = TRAINER_NONE },
};
