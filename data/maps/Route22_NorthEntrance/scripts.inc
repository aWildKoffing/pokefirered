Route22_NorthEntrance_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Route22_NorthEntrance_OnTransition
	.byte 0

Route22_NorthEntrance_OnTransition::
	call_if_set FLAG_SYS_GAME_CLEAR, Route22_NorthEntrance_EventScript_MoveMtSilverGuard
	end

Route22_NorthEntrance_EventScript_MoveMtSilverGuard::
	setobjectxyperm LOCALID_MT_SILVER_GUARD, 2, 7
	return

Route22_NorthEntrance_EventScript_BoulderBadgeGuard::
	lock
	faceplayer
	setvar VAR_TEMP_1, 1
	bufferstdstring STR_VAR_1, STDSTRING_BOULDER_BADGE
	goto Route22_NorthEntrance_EventScript_BadgeGuard
	end

Route22_NorthEntrance_EventScript_BoulderBadgeGuardTrigger::
	lockall
	setvar VAR_TEMP_1, 1
	setvar VAR_0x8009, 1
	bufferstdstring STR_VAR_1, STDSTRING_BOULDER_BADGE
	goto Route23_EventScript_BadgeGuardTrigger
	end

Route22_NorthEntrance_EventScript_MtSilverGuard::
	lock
	faceplayer
	goto_if_set FLAG_SYS_GAME_CLEAR, Route22_NorthEntrance_EventScript_MtSilverGuardGameClear
	msgbox Route22_NorthEntrance_Text_OnlyChampionsMayPass
	release
	end

Route22_NorthEntrance_EventScript_MtSilverGuardGameClear::
	msgbox Route22_NorthEntrance_Text_MtSilverIsYoursToClimb
	release
	end
