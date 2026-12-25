#include "global.h"
#include "sprite.h"
#include "player_character.h"
#include "player_color.h"
#include "constants/trainers.h"

extern const u8 gText_Red[];
extern const u8 gText_Leaf[];
extern const u8 gText_Brendan[];
extern const u8 gText_May[];
extern const u8 gText_Cooltrainer[];
extern const u8 gText_Youngster[];
extern const u8 gText_Scientist[];
extern const u8 gText_Hiker[];
extern const u8 gText_Lass[];
extern const u8 gText_Beauty[];
extern const u8 gText_BattleGirl[];
extern const u16 gFieldEffectObjectPic_Bird[];

static const u32 sMapIcon_Brendan[] = INCBIN_U32("graphics/player_characters/brendan/map_icon.4bpp.lz");
static const u32 sMapIcon_May[] = INCBIN_U32("graphics/player_characters/may/map_icon.4bpp.lz");
static const u32 sMapIcon_CooltrainerM[] = INCBIN_U32("graphics/player_characters/cooltrainer_m/map_icon.4bpp.lz");
static const u32 sMapIcon_Youngster[] = INCBIN_U32("graphics/player_characters/youngster/map_icon.4bpp.lz");
static const u32 sMapIcon_Scientist[] = INCBIN_U32("graphics/player_characters/scientist/map_icon.4bpp.lz");
static const u32 sMapIcon_Hiker[] = INCBIN_U32("graphics/player_characters/hiker/map_icon.4bpp.lz");
static const u32 sMapIcon_Lass[] = INCBIN_U32("graphics/player_characters/lass/map_icon.4bpp.lz");
static const u32 sMapIcon_CooltrainerF[] = INCBIN_U32("graphics/player_characters/cooltrainer_f/map_icon.4bpp.lz");
static const u32 sMapIcon_Beauty[] = INCBIN_U32("graphics/player_characters/beauty/map_icon.4bpp.lz");
static const u32 sMapIcon_BattleGirl[] = INCBIN_U32("graphics/player_characters/battle_girl/map_icon.4bpp.lz");
static const u16 sFlyPic_Brendan[] = INCBIN_U16("graphics/player_characters/brendan/fly.4bpp");
static const u16 sFlyPic_May[] = INCBIN_U16("graphics/player_characters/may/fly.4bpp");
static const u16 sFlyPic_CooltrainerM[] = INCBIN_U16("graphics/player_characters/cooltrainer_m/fly.4bpp");
static const u16 sFlyPic_Youngster[] = INCBIN_U16("graphics/player_characters/youngster/fly.4bpp");
static const u16 sFlyPic_Scientist[] = INCBIN_U16("graphics/player_characters/scientist/fly.4bpp");
static const u16 sFlyPic_Hiker[] = INCBIN_U16("graphics/player_characters/hiker/fly.4bpp");
static const u16 sFlyPic_Lass[] = INCBIN_U16("graphics/player_characters/lass/fly.4bpp");
static const u16 sFlyPic_CooltrainerF[] = INCBIN_U16("graphics/player_characters/cooltrainer_f/fly.4bpp");
static const u16 sFlyPic_Beauty[] = INCBIN_U16("graphics/player_characters/beauty/fly.4bpp");
static const u16 sFlyPic_BattleGirl[] = INCBIN_U16("graphics/player_characters/battle_girl/fly.4bpp");
static const u32 sCreditsTiles_Brendan[] = INCBIN_U32("graphics/player_characters/brendan/credits.4bpp.lz");
static const u32 sCreditsTiles_May[] = INCBIN_U32("graphics/player_characters/may/credits.4bpp.lz");
static const u32 sCreditsTiles_CooltrainerM[] = INCBIN_U32("graphics/player_characters/cooltrainer_m/credits.4bpp.lz");
static const u32 sCreditsTiles_Youngster[] = INCBIN_U32("graphics/player_characters/youngster/credits.4bpp.lz");
static const u32 sCreditsTiles_Scientist[] = INCBIN_U32("graphics/player_characters/scientist/credits.4bpp.lz");
static const u32 sCreditsTiles_Hiker[] = INCBIN_U32("graphics/player_characters/hiker/credits.4bpp.lz");
static const u32 sCreditsTiles_Lass[] = INCBIN_U32("graphics/player_characters/lass/credits.4bpp.lz");
static const u32 sCreditsTiles_CooltrainerF[] = INCBIN_U32("graphics/player_characters/cooltrainer_f/credits.4bpp.lz");
static const u32 sCreditsTiles_Beauty[] = INCBIN_U32("graphics/player_characters/beauty/credits.4bpp.lz");
static const u32 sCreditsTiles_BattleGirl[] = INCBIN_U32("graphics/player_characters/battle_girl/credits.4bpp.lz");
static const u16 sCreditsPalette_Brendan[] = INCBIN_U16("graphics/player_characters/brendan/credits.gbapal");
static const u16 sCreditsPalette_May[] = INCBIN_U16("graphics/player_characters/may/credits.gbapal");
static const u16 sCreditsPalette_CooltrainerM[] = INCBIN_U16("graphics/player_characters/cooltrainer_m/credits.gbapal");
static const u16 sCreditsPalette_Youngster[] = INCBIN_U16("graphics/player_characters/youngster/credits.gbapal");
static const u16 sCreditsPalette_Scientist[] = INCBIN_U16("graphics/player_characters/scientist/credits.gbapal");
static const u16 sCreditsPalette_Hiker[] = INCBIN_U16("graphics/player_characters/hiker/credits.gbapal");
static const u16 sCreditsPalette_Lass[] = INCBIN_U16("graphics/player_characters/lass/credits.gbapal");
static const u16 sCreditsPalette_CooltrainerF[] = INCBIN_U16("graphics/player_characters/cooltrainer_f/credits.gbapal");
static const u16 sCreditsPalette_Beauty[] = INCBIN_U16("graphics/player_characters/beauty/credits.gbapal");
static const u16 sCreditsPalette_BattleGirl[] = INCBIN_U16("graphics/player_characters/battle_girl/credits.gbapal");

// In the order of the Fly bird's own frames: alone, then flying out and in with Red, and with Leaf
#define FLY_PICS(pic)                                       \
{                                                           \
    overworld_frame(gFieldEffectObjectPic_Bird, 8, 8, 0),   \
    overworld_frame(pic, 8, 8, 0),                          \
    overworld_frame(pic, 8, 8, 1),                          \
    overworld_frame(pic, 8, 8, 0),                          \
    overworld_frame(pic, 8, 8, 1),                          \
}

static const struct SpriteFrameImage sFlyPics_Brendan[] = FLY_PICS(sFlyPic_Brendan);
static const struct SpriteFrameImage sFlyPics_May[] = FLY_PICS(sFlyPic_May);
static const struct SpriteFrameImage sFlyPics_CooltrainerM[] = FLY_PICS(sFlyPic_CooltrainerM);
static const struct SpriteFrameImage sFlyPics_Youngster[] = FLY_PICS(sFlyPic_Youngster);
static const struct SpriteFrameImage sFlyPics_Scientist[] = FLY_PICS(sFlyPic_Scientist);
static const struct SpriteFrameImage sFlyPics_Hiker[] = FLY_PICS(sFlyPic_Hiker);
static const struct SpriteFrameImage sFlyPics_Lass[] = FLY_PICS(sFlyPic_Lass);
static const struct SpriteFrameImage sFlyPics_CooltrainerF[] = FLY_PICS(sFlyPic_CooltrainerF);
static const struct SpriteFrameImage sFlyPics_Beauty[] = FLY_PICS(sFlyPic_Beauty);
static const struct SpriteFrameImage sFlyPics_BattleGirl[] = FLY_PICS(sFlyPic_BattleGirl);

static const struct PlayerCharacter sPlayerCharacters[PLAYER_CHARACTER_COUNT] =
{
    [PLAYER_CHARACTER_RED] = {
        .name = gText_Red,
        .gender = MALE,
        .originalColor = PLAYER_COLOR_RED,
        .frontPicId = TRAINER_PIC_RED,
        .backPicId = TRAINER_BACK_PIC_RED,
        .heldBallX = 23,
        .heldBallY = 11,
    },
    [PLAYER_CHARACTER_LEAF] = {
        .name = gText_Leaf,
        .gender = FEMALE,
        .originalColor = PLAYER_COLOR_RED,
        .frontPicId = TRAINER_PIC_LEAF,
        .backPicId = TRAINER_BACK_PIC_LEAF,
        .heldBallX = 23,
        .heldBallY = 13,
    },
    [PLAYER_CHARACTER_BRENDAN] = {
        .name = gText_Brendan,
        .gender = MALE,
        .originalColor = PLAYER_COLOR_GREEN,
        .frontPicId = TRAINER_PIC_BRENDAN,
        .backPicId = TRAINER_BACK_PIC_BRENDAN,
        .heldBallX = 23,
        .heldBallY = 11,
        .mapIcon = sMapIcon_Brendan,
        .flyPics = sFlyPics_Brendan,
        .creditsTiles = sCreditsTiles_Brendan,
        .creditsPalette = sCreditsPalette_Brendan,
        .creditsFrames = 4,
    },
    [PLAYER_CHARACTER_MAY] = {
        .name = gText_May,
        .gender = FEMALE,
        .originalColor = PLAYER_COLOR_RED,
        .frontPicId = TRAINER_PIC_MAY,
        .backPicId = TRAINER_BACK_PIC_MAY,
        .heldBallX = 23,
        .heldBallY = 13,
        .mapIcon = sMapIcon_May,
        .flyPics = sFlyPics_May,
        .creditsTiles = sCreditsTiles_May,
        .creditsPalette = sCreditsPalette_May,
        .creditsFrames = 4,
    },
    [PLAYER_CHARACTER_COOLTRAINER_M] = {
        .name = gText_Cooltrainer,
        .gender = MALE,
        .originalColor = PLAYER_COLOR_RED,
        .frontPicId = TRAINER_PIC_PLAYER_COOLTRAINER_M,
        .backPicId = TRAINER_BACK_PIC_COOLTRAINER_M,
        .heldBallX = 24,
        .heldBallY = 5,
        .mapIcon = sMapIcon_CooltrainerM,
        .flyPics = sFlyPics_CooltrainerM,
        .creditsTiles = sCreditsTiles_CooltrainerM,
        .creditsPalette = sCreditsPalette_CooltrainerM,
        .creditsFrames = 6,
    },
    [PLAYER_CHARACTER_YOUNGSTER] = {
        .name = gText_Youngster,
        .gender = MALE,
        .originalColor = PLAYER_COLOR_BLUE,
        .frontPicId = TRAINER_PIC_PLAYER_YOUNGSTER,
        .backPicId = TRAINER_BACK_PIC_YOUNGSTER,
        .heldBallX = 23,
        .heldBallY = 11,
        .mapIcon = sMapIcon_Youngster,
        .flyPics = sFlyPics_Youngster,
        .creditsTiles = sCreditsTiles_Youngster,
        .creditsPalette = sCreditsPalette_Youngster,
        .creditsFrames = 6,
    },
    [PLAYER_CHARACTER_SCIENTIST] = {
        .name = gText_Scientist,
        .gender = MALE,
        .originalColor = PLAYER_COLOR_BLUE,
        .frontPicId = TRAINER_PIC_PLAYER_SCIENTIST,
        .backPicId = TRAINER_BACK_PIC_SCIENTIST,
        .heldBallX = 24,
        .heldBallY = 5,
        .mapIcon = sMapIcon_Scientist,
        .flyPics = sFlyPics_Scientist,
        .creditsTiles = sCreditsTiles_Scientist,
        .creditsPalette = sCreditsPalette_Scientist,
        .creditsFrames = 6,
    },
    [PLAYER_CHARACTER_HIKER] = {
        .name = gText_Hiker,
        .gender = MALE,
        .originalColor = PLAYER_COLOR_BLUE,
        .frontPicId = TRAINER_PIC_PLAYER_HIKER,
        .backPicId = TRAINER_BACK_PIC_HIKER,
        .heldBallX = 23,
        .heldBallY = 11,
        .mapIcon = sMapIcon_Hiker,
        .flyPics = sFlyPics_Hiker,
        .creditsTiles = sCreditsTiles_Hiker,
        .creditsPalette = sCreditsPalette_Hiker,
        .creditsFrames = 6,
    },
    [PLAYER_CHARACTER_LASS] = {
        .name = gText_Lass,
        .gender = FEMALE,
        .originalColor = PLAYER_COLOR_BLUE,
        .frontPicId = TRAINER_PIC_PLAYER_LASS,
        .backPicId = TRAINER_BACK_PIC_LASS,
        .heldBallX = 23,
        .heldBallY = 13,
        .mapIcon = sMapIcon_Lass,
        .flyPics = sFlyPics_Lass,
        .creditsTiles = sCreditsTiles_Lass,
        .creditsPalette = sCreditsPalette_Lass,
        .creditsFrames = 6,
    },
    [PLAYER_CHARACTER_COOLTRAINER_F] = {
        .name = gText_Cooltrainer,
        .gender = FEMALE,
        .originalColor = PLAYER_COLOR_RED,
        .frontPicId = TRAINER_PIC_PLAYER_COOLTRAINER_F,
        .backPicId = TRAINER_BACK_PIC_COOLTRAINER_F,
        .heldBallX = 23,
        .heldBallY = 13,
        .mapIcon = sMapIcon_CooltrainerF,
        .flyPics = sFlyPics_CooltrainerF,
        .creditsTiles = sCreditsTiles_CooltrainerF,
        .creditsPalette = sCreditsPalette_CooltrainerF,
        .creditsFrames = 6,
    },
    [PLAYER_CHARACTER_BEAUTY] = {
        .name = gText_Beauty,
        .gender = FEMALE,
        .originalColor = PLAYER_COLOR_PURPLE,
        .frontPicId = TRAINER_PIC_PLAYER_BEAUTY,
        .backPicId = TRAINER_BACK_PIC_BEAUTY,
        .heldBallX = 23,
        .heldBallY = 13,
        .mapIcon = sMapIcon_Beauty,
        .flyPics = sFlyPics_Beauty,
        .creditsTiles = sCreditsTiles_Beauty,
        .creditsPalette = sCreditsPalette_Beauty,
        .creditsFrames = 6,
    },
    [PLAYER_CHARACTER_BATTLE_GIRL] = {
        .name = gText_BattleGirl,
        .gender = FEMALE,
        .originalColor = PLAYER_COLOR_RED,
        .frontPicId = TRAINER_PIC_PLAYER_BATTLE_GIRL,
        .backPicId = TRAINER_BACK_PIC_BATTLE_GIRL,
        .heldBallX = 23,
        .heldBallY = 13,
        .mapIcon = sMapIcon_BattleGirl,
        .flyPics = sFlyPics_BattleGirl,
        .creditsTiles = sCreditsTiles_BattleGirl,
        .creditsPalette = sCreditsPalette_BattleGirl,
        .creditsFrames = 6,
    },
};

// Saves from before there were extra characters hold 0 for both genders
u8 GetPlayerCharacterId(void)
{
    if (gSaveBlock2Ptr->playerCharacter < FIRST_EXTRA_PLAYER_CHARACTER)
        return gSaveBlock2Ptr->playerGender;
    return gSaveBlock2Ptr->playerCharacter;
}

const struct PlayerCharacter *GetPlayerCharacter(void)
{
    return &sPlayerCharacters[GetPlayerCharacterId()];
}

bool8 IsPlayerExtraCharacter(void)
{
    return GetPlayerCharacterId() >= FIRST_EXTRA_PLAYER_CHARACTER;
}

// Fills ids, which must have room for PLAYER_CHARACTER_COUNT, and returns how many there are
u8 GetPlayerCharactersOfGender(u8 gender, u8 *ids)
{
    u8 i, count = 0;

    for (i = 0; i < PLAYER_CHARACTER_COUNT; i++)
    {
        if (sPlayerCharacters[i].gender == gender)
            ids[count++] = i;
    }
    return count;
}

const u8 *GetPlayerCharacterName(u8 id)
{
    return sPlayerCharacters[id].name;
}

u8 GetPlayerFrontPicId(void)
{
    return GetPlayerCharacter()->frontPicId;
}

u8 GetPlayerBackPicId(void)
{
    return GetPlayerCharacter()->backPicId;
}
