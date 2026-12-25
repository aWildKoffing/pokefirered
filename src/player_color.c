#include "global.h"
#include "palette.h"
#include "player_character.h"
#include "player_color.h"

// The player's palettes keep the colors of the clothes that can be recolored in the same
// positions for every character, so only those are replaced after the palette is loaded.
// The map palette is also used by the surf blob and the Fly bird, which don't use these positions.
#define SPRITE_COLORS_START     11 // Map sprites, back pics, credits and region map icons
#define FRONT_PIC_COLORS_START  12
#define INTRO_PIC_COLORS_START  27

// From light to dark
struct PlayerColor
{
    u16 clothes[2];
    u16 reflection[2];
    u16 introPic[5]; // Red and Leaf only
};

static const struct PlayerColor sPlayerColors[PLAYER_COLOR_COUNT] =
{
    // Red and Leaf's palettes have this one, so it is only for characters with another original color
    [PLAYER_COLOR_RED] = {
        .clothes = {RGB(31, 13, 9), RGB(24, 7, 7)},
        .reflection = {RGB(31, 21, 17), RGB(31, 15, 15)},
    },
    [PLAYER_COLOR_BLUE] = {
        .clothes = {RGB(11, 19, 31), RGB(6, 11, 25)},
        .reflection = {RGB(19, 27, 31), RGB(14, 19, 31)},
        .introPic = {RGB(15, 19, 28), RGB(11, 15, 25), RGB(8, 12, 22), RGB(5, 8, 18), RGB(2, 4, 12)},
    },
    [PLAYER_COLOR_GREEN] = {
        .clothes = {RGB(11, 25, 13), RGB(5, 17, 9)},
        .reflection = {RGB(19, 31, 21), RGB(13, 25, 17)},
        .introPic = {RGB(13, 23, 14), RGB(10, 19, 11), RGB(7, 16, 8), RGB(4, 12, 6), RGB(2, 7, 3)},
    },
    [PLAYER_COLOR_PURPLE] = {
        .clothes = {RGB(23, 15, 29), RGB(15, 8, 22)},
        .reflection = {RGB(31, 23, 31), RGB(23, 16, 30)},
        .introPic = {RGB(22, 16, 27), RGB(18, 12, 24), RGB(15, 9, 20), RGB(11, 6, 16), RGB(6, 2, 10)},
    },
    [PLAYER_COLOR_BLACK] = {
        .clothes = {RGB(13, 13, 15), RGB(7, 7, 9)},
        .reflection = {RGB(21, 21, 23), RGB(15, 15, 17)},
        .introPic = {RGB(14, 14, 16), RGB(11, 11, 13), RGB(8, 8, 10), RGB(6, 6, 8), RGB(3, 3, 4)},
    },
};

void RecolorPlayerSpritePalette(u16 palOffset)
{
    if (gSaveBlock2Ptr->playerColor != GetPlayerCharacter()->originalColor)
        LoadPalette(sPlayerColors[gSaveBlock2Ptr->playerColor].clothes, palOffset + SPRITE_COLORS_START, sizeof(sPlayerColors[0].clothes));
}

void RecolorPlayerReflectionPalette(u16 palOffset)
{
    if (gSaveBlock2Ptr->playerColor != GetPlayerCharacter()->originalColor)
        LoadPalette(sPlayerColors[gSaveBlock2Ptr->playerColor].reflection, palOffset + SPRITE_COLORS_START, sizeof(sPlayerColors[0].reflection));
}

void RecolorPlayerFrontPicPalette(u16 palOffset)
{
    if (gSaveBlock2Ptr->playerColor != GetPlayerCharacter()->originalColor)
        LoadPalette(sPlayerColors[gSaveBlock2Ptr->playerColor].clothes, palOffset + FRONT_PIC_COLORS_START, sizeof(sPlayerColors[0].clothes));
}

void RecolorPlayerIntroPicPalette(u16 palOffset)
{
    if (gSaveBlock2Ptr->playerColor != GetPlayerCharacter()->originalColor)
        LoadPalette(sPlayerColors[gSaveBlock2Ptr->playerColor].introPic, palOffset + INTRO_PIC_COLORS_START, sizeof(sPlayerColors[0].introPic));
}
