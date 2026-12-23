#include "global.h"
#include "event_object_movement.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "follower_mon.h"
#include "metatile_behavior.h"
#include "overworld.h"
#include "pokemon.h"
#include "quest_log.h"
#include "constants/event_object_movement.h"
#include "constants/event_objects.h"
#include "constants/species.h"

// The first party Pokémon able to battle follows the player in the overworld.
//
// The follower is a normal object event with the reserved local id LOCALID_FOLLOWER_MON.
// Each tile the player leaves is added to a trail, and the follower walks along that trail.
// Watching the player's coordinates (rather than input) means that scripted and forced
// movement are followed as well.
//
// There is no follower after a warp, or after getting off the bike or out of the water, until
// the player takes a step. It then appears on the tile being left, underneath the player.

#define TRAIL_LENGTH 8

#define GFX_NONE 0 // OBJ_EVENT_GFX_RED_NORMAL, which is never a follower

struct FollowerMonTrail
{
    struct Coords16 playerCoords; // Where the player was on the previous frame
    struct Coords16 tiles[TRAIL_LENGTH]; // Tiles still to be visited, oldest first
    u8 count;
};

static EWRAM_DATA struct FollowerMonTrail sTrail = {};

// Only species whose existing overworld sprite has front, back and side frames.
// All of them use the shared NPC palettes, which are always loaded.
static const u8 sFollowerMonGraphicsIds[NUM_SPECIES] = {
    [SPECIES_PIDGEY]     = OBJ_EVENT_GFX_PIDGEY,
    [SPECIES_PIDGEOT]    = OBJ_EVENT_GFX_PIDGEOT,
    [SPECIES_SPEAROW]    = OBJ_EVENT_GFX_SPEAROW,
    [SPECIES_FEAROW]     = OBJ_EVENT_GFX_FEAROW,
    [SPECIES_PIKACHU]    = OBJ_EVENT_GFX_PIKACHU,
    [SPECIES_NIDORAN_F]  = OBJ_EVENT_GFX_NIDORAN_F,
    [SPECIES_NIDORAN_M]  = OBJ_EVENT_GFX_NIDORAN_M,
    [SPECIES_NIDORINO]   = OBJ_EVENT_GFX_NIDORINO,
    [SPECIES_CLEFAIRY]   = OBJ_EVENT_GFX_CLEFAIRY,
    [SPECIES_JIGGLYPUFF] = OBJ_EVENT_GFX_JIGGLYPUFF,
    [SPECIES_WIGGLYTUFF] = OBJ_EVENT_GFX_WIGGLYTUFF,
    [SPECIES_MEOWTH]     = OBJ_EVENT_GFX_MEOWTH,
    [SPECIES_PSYDUCK]    = OBJ_EVENT_GFX_PSYDUCK,
    [SPECIES_POLIWRATH]  = OBJ_EVENT_GFX_POLIWRATH,
    [SPECIES_MACHOP]     = OBJ_EVENT_GFX_MACHOP,
    [SPECIES_MACHOKE]    = OBJ_EVENT_GFX_MACHOKE,
    [SPECIES_SLOWPOKE]   = OBJ_EVENT_GFX_SLOWPOKE,
    [SPECIES_SLOWBRO]    = OBJ_EVENT_GFX_SLOWBRO,
    [SPECIES_DODUO]      = OBJ_EVENT_GFX_DODUO,
    [SPECIES_SEEL]       = OBJ_EVENT_GFX_SEEL,
    [SPECIES_VOLTORB]    = OBJ_EVENT_GFX_VOLTORB,
    [SPECIES_CUBONE]     = OBJ_EVENT_GFX_CUBONE,
    [SPECIES_CHANSEY]    = OBJ_EVENT_GFX_CHANSEY,
    [SPECIES_KANGASKHAN] = OBJ_EVENT_GFX_KANGASKHAN,
    [SPECIES_LAPRAS]     = OBJ_EVENT_GFX_LAPRAS,
    [SPECIES_OMANYTE]    = OBJ_EVENT_GFX_OMANYTE,
    [SPECIES_KABUTO]     = OBJ_EVENT_GFX_KABUTO,
};

bool8 IsFollowerMon(const struct ObjectEvent *objectEvent)
{
    return objectEvent->localId == LOCALID_FOLLOWER_MON;
}

static struct ObjectEvent *GetFollowerMon(void)
{
    u8 i;

    for (i = 0; i < OBJECT_EVENTS_COUNT; i++)
    {
        if (gObjectEvents[i].active && IsFollowerMon(&gObjectEvents[i]))
            return &gObjectEvents[i];
    }
    return NULL;
}

static u8 GetFollowerMonGraphicsId(void)
{
    u8 i;
    u16 species;

    if (gPlayerAvatar.flags & (PLAYER_AVATAR_FLAG_MACH_BIKE | PLAYER_AVATAR_FLAG_ACRO_BIKE | PLAYER_AVATAR_FLAG_SURFING | PLAYER_AVATAR_FLAG_UNDERWATER))
        return GFX_NONE;

    for (i = 0; i < PARTY_SIZE; i++)
    {
        if (GetMonData(&gPlayerParty[i], MON_DATA_HP) == 0)
            continue;
        species = GetMonData(&gPlayerParty[i], MON_DATA_SPECIES_OR_EGG);
        if (species != SPECIES_NONE && species < NUM_SPECIES)
            return sFollowerMonGraphicsIds[species];
    }
    return GFX_NONE;
}

// Ledges and doors are impassable tiles that the player crosses in a special way.
static bool8 CanFollowerMonStandAt(s16 x, s16 y)
{
    return !MapGridGetCollisionAt(x, y) && !MetatileBehavior_IsSurfable(MapGridGetMetatileBehaviorAt(x, y));
}

static void SpawnFollowerMon(u8 graphicsId, s16 x, s16 y, u8 elevation, u8 direction)
{
    u8 objectEventId = SpawnSpecialObjectEventParameterized(graphicsId, MOVEMENT_TYPE_FACE_DOWN, LOCALID_FOLLOWER_MON, x, y, elevation);

    if (objectEventId != OBJECT_EVENTS_COUNT)
        ObjectEventTurn(&gObjectEvents[objectEventId], direction);
}

static void RemoveFollowerMon(struct ObjectEvent *follower)
{
    sTrail.count = 0;
    RemoveObjectEvent(follower);
}

static void AddToTrail(s16 x, s16 y)
{
    if (sTrail.count == TRAIL_LENGTH)
    {
        u8 i;

        for (i = 1; i < TRAIL_LENGTH; i++)
            sTrail.tiles[i - 1] = sTrail.tiles[i];
        sTrail.count--;
    }
    sTrail.tiles[sTrail.count].x = x;
    sTrail.tiles[sTrail.count].y = y;
    sTrail.count++;
}

static struct Coords16 PopFromTrail(void)
{
    u8 i;
    struct Coords16 tile = sTrail.tiles[0];

    sTrail.count--;
    for (i = 0; i < sTrail.count; i++)
        sTrail.tiles[i] = sTrail.tiles[i + 1];
    return tile;
}

// Match the player's speed, or go faster if the follower has fallen behind.
static u8 GetFollowerMonStepAction(const struct ObjectEvent *player, u8 direction)
{
    switch (player->movementActionId)
    {
    case MOVEMENT_ACTION_WALK_SLOWER_DOWN ... MOVEMENT_ACTION_WALK_SLOWER_RIGHT:
        if (sTrail.count == 0)
            return GetWalkSlowerMovementAction(direction);
        break;
    case MOVEMENT_ACTION_WALK_SLOW_DOWN ... MOVEMENT_ACTION_WALK_SLOW_RIGHT:
        if (sTrail.count == 0)
            return GetWalkSlowMovementAction(direction);
        break;
    case MOVEMENT_ACTION_WALK_FAST_DOWN ... MOVEMENT_ACTION_WALK_FAST_RIGHT:
    case MOVEMENT_ACTION_PLAYER_RUN_DOWN ... MOVEMENT_ACTION_PLAYER_RUN_RIGHT_SLOW:
    case MOVEMENT_ACTION_SPIN_DOWN ... MOVEMENT_ACTION_SPIN_RIGHT:
        if (sTrail.count == 0)
            return GetWalkFastMovementAction(direction);
        return GetWalkFasterMovementAction(direction);
    case MOVEMENT_ACTION_RIDE_WATER_CURRENT_DOWN ... MOVEMENT_ACTION_SLIDE_RIGHT:
        return GetWalkFasterMovementAction(direction);
    default:
        if (sTrail.count == 0)
            return GetWalkNormalMovementAction(direction);
        break;
    }
    return GetWalkFastMovementAction(direction);
}

static u8 GetDirectionOfOffset(s16 dx, s16 dy)
{
    if (dx == 0)
        return dy > 0 ? DIR_SOUTH : DIR_NORTH;
    return dx > 0 ? DIR_EAST : DIR_WEST;
}

static void MoveFollowerMonAlongTrail(struct ObjectEvent *follower, const struct ObjectEvent *player)
{
    while (sTrail.count != 0)
    {
        struct Coords16 tile = PopFromTrail();
        s16 dx = tile.x - follower->currentCoords.x;
        s16 dy = tile.y - follower->currentCoords.y;
        u8 distance = abs(dx) + abs(dy);
        u8 direction = GetDirectionOfOffset(dx, dy);

        if (distance == 0)
            continue;

        if (distance == 1)
            ObjectEventSetHeldMovement(follower, GetFollowerMonStepAction(player, direction));
        else if (distance == 2 && (dx == 0 || dy == 0)) // The player jumped down a ledge
            ObjectEventSetHeldMovement(follower, GetJump2MovementAction(direction));
        else // Lost the player
            RemoveFollowerMon(follower);
        return;
    }
}

// Scripted characters and approaching trainers can walk onto the follower's tile.
static bool8 IsFollowerMonTileOccupied(const struct ObjectEvent *follower)
{
    u8 i;

    for (i = 0; i < OBJECT_EVENTS_COUNT; i++)
    {
        if (gObjectEvents[i].active
         && &gObjectEvents[i] != follower
         && gObjectEvents[i].currentCoords.x == follower->currentCoords.x
         && gObjectEvents[i].currentCoords.y == follower->currentCoords.y)
            return TRUE;
    }
    return FALSE;
}

// Called every overworld frame, after sprites have moved and before the camera does.
void UpdateFollowerMon(void)
{
    struct ObjectEvent *player = &gObjectEvents[gPlayerAvatar.objectEventId];
    struct ObjectEvent *follower;
    struct Coords16 left = sTrail.playerCoords;
    bool8 playerStepped = FALSE;
    u8 graphicsId;

    if (IsUpdateLinkStateCBActive() || QL_GetPlaybackState() == QL_PLAYBACK_STATE_RUNNING || gQuestLogState == QL_STATE_PLAYBACK)
        return;

    if (!player->active || !player->isPlayer) // e.g. the scenes in the credits
        return;

    follower = GetFollowerMon();
    if (follower == NULL)
        sTrail.count = 0;

    if (player->currentCoords.x != left.x || player->currentCoords.y != left.y)
    {
        sTrail.playerCoords = player->currentCoords;
        playerStepped = (player->previousCoords.x == left.x && player->previousCoords.y == left.y);
        if (!playerStepped)
        {
            // The player was placed here, by loading a map or a save, or by a script.
            sTrail.count = 0;
            if (follower != NULL
             && abs(player->currentCoords.x - follower->currentCoords.x) + abs(player->currentCoords.y - follower->currentCoords.y) > 1)
            {
                RemoveFollowerMon(follower);
                follower = NULL;
            }
        }
    }

    graphicsId = GetFollowerMonGraphicsId();
    if (graphicsId == GFX_NONE)
    {
        if (follower != NULL)
            RemoveFollowerMon(follower);
        return;
    }

    if (playerStepped && CanFollowerMonStandAt(left.x, left.y))
    {
        if (follower == NULL)
        {
            SpawnFollowerMon(graphicsId, left.x, left.y, player->previousElevation, player->facingDirection);
            return;
        }
        AddToTrail(left.x, left.y);
    }

    if (follower == NULL || ObjectEventClearHeldMovementIfFinished(follower) == 0)
        return;

    if (follower->graphicsId != graphicsId)
    {
        // The party leader changed. Sprite sizes can differ, so make a new object.
        struct ObjectEvent old = *follower;

        RemoveObjectEvent(follower);
        SpawnFollowerMon(graphicsId, old.currentCoords.x, old.currentCoords.y, old.previousElevation, old.facingDirection);
        return;
    }

    // While the trail isn't empty the follower is about to move off its tile, so sharing it is fine.
    follower->invisible = player->invisible || (sTrail.count == 0 && IsFollowerMonTileOccupied(follower));
    MoveFollowerMonAlongTrail(follower, player);
}

// Crossing a map connection changes the origin of all object event coordinates.
void ShiftFollowerMonCoords(s16 dx, s16 dy)
{
    u8 i;

    sTrail.playerCoords.x -= dx;
    sTrail.playerCoords.y -= dy;
    for (i = 0; i < sTrail.count; i++)
    {
        sTrail.tiles[i].x -= dx;
        sTrail.tiles[i].y -= dy;
    }
}
