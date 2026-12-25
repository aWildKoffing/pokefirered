#ifndef GUARD_PLAYER_COLOR_H
#define GUARD_PLAYER_COLOR_H

// Chosen in Oak's speech and stored in gSaveBlock2Ptr->playerColor.
// Red must stay 0, which is what older saves hold: Red and Leaf's original color.
enum {
    PLAYER_COLOR_RED,
    PLAYER_COLOR_BLUE,
    PLAYER_COLOR_GREEN,
    PLAYER_COLOR_PURPLE,
    PLAYER_COLOR_BLACK,
    PLAYER_COLOR_COUNT
};

void RecolorPlayerSpritePalette(u16 palOffset);
void RecolorPlayerReflectionPalette(u16 palOffset);
void RecolorPlayerFrontPicPalette(u16 palOffset);
void RecolorPlayerIntroPicPalette(u16 palOffset);

#endif // GUARD_PLAYER_COLOR_H
