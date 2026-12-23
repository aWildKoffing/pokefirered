#ifndef GUARD_FOLLOWER_MON_H
#define GUARD_FOLLOWER_MON_H

void UpdateFollowerMon(void);
void ShiftFollowerMonCoords(s16 dx, s16 dy);
bool8 IsFollowerMon(const struct ObjectEvent *objectEvent);

#endif // GUARD_FOLLOWER_MON_H
