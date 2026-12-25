#ifndef GUARD_PLAYER_CHARACTER_H
#define GUARD_PLAYER_CHARACTER_H

#include "constants/event_objects.h"

// Chosen in Oak's speech and stored in gSaveBlock2Ptr->playerCharacter, so don't reorder these.
// The first two must match MALE and FEMALE: see GetPlayerCharacterId.
enum {
    PLAYER_CHARACTER_RED,
    PLAYER_CHARACTER_LEAF,
    PLAYER_CHARACTER_BRENDAN,
    PLAYER_CHARACTER_MAY,
    PLAYER_CHARACTER_COOLTRAINER_M,
    PLAYER_CHARACTER_YOUNGSTER,
    PLAYER_CHARACTER_SCIENTIST,
    PLAYER_CHARACTER_HIKER,
    PLAYER_CHARACTER_LASS,
    PLAYER_CHARACTER_COOLTRAINER_F,
    PLAYER_CHARACTER_BEAUTY,
    PLAYER_CHARACTER_BATTLE_GIRL,
    PLAYER_CHARACTER_COUNT
};

#define FIRST_EXTRA_PLAYER_CHARACTER PLAYER_CHARACTER_BRENDAN

struct PlayerCharacter
{
    const u8 *name;
    u8 gender;
    u8 originalColor;  // PLAYER_COLOR_* that the palettes have
    u8 frontPicId;
    u8 backPicId;
    u8 heldBallX; // where the back sprite's hand holds a Safari Ball: see AnimTask_ThrowBallSpecial
    u8 heldBallY;
    // The rest is only for the extra characters. Red and Leaf's art is used where it always was.
    const u32 *mapIcon; // uses the map palette
    const struct SpriteFrameImage *flyPics;
    const u32 *creditsTiles;
    const u16 *creditsPalette;
    u8 creditsFrames;  // 4 or 6
};

// Indexed by character - FIRST_EXTRA_PLAYER_CHARACTER
extern const struct ObjectEventGraphicsInfo *const gPlayerCharacterGraphicsInfo[][OBJ_EVENT_GFX_GREEN_NORMAL];
extern const u16 *const gPlayerCharacterMapPalettes[];
extern const u16 *const gPlayerCharacterReflectionPalettes[];

u8 GetPlayerCharacterId(void);
const struct PlayerCharacter *GetPlayerCharacter(void);
bool8 IsPlayerExtraCharacter(void);
u8 GetPlayerCharactersOfGender(u8 gender, u8 *ids);
const u8 *GetPlayerCharacterName(u8 id);
u8 GetPlayerFrontPicId(void);
u8 GetPlayerBackPicId(void);

#endif // GUARD_PLAYER_CHARACTER_H
