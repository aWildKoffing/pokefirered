MtSilver_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, MtSilver_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

MtSilver_PokemonCenter_1F_OnTransition::
	setrespawn HEAL_LOCATION_MT_SILVER
	end

MtSilver_PokemonCenter_1F_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

MtSilver_PokemonCenter_1F_EventScript_Hiker::
	msgbox MtSilver_PokemonCenter_1F_Text_StairsWereCut, MSGBOX_NPC
	end

MtSilver_PokemonCenter_1F_EventScript_OldMan::
	msgbox MtSilver_PokemonCenter_1F_Text_SteamBehindWaterfall, MSGBOX_NPC
	end
