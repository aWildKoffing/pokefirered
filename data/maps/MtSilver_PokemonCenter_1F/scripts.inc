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

MtSilver_PokemonCenter_1F_EventScript_CooltrainerF::
	msgbox MtSilver_PokemonCenter_1F_Text_IceOnUpperFloors, MSGBOX_NPC
	end

MtSilver_PokemonCenter_1F_EventScript_OldMan::
	msgbox MtSilver_PokemonCenter_1F_Text_SteamBehindWaterfall, MSGBOX_NPC
	end

MtSilver_PokemonCenter_1F_EventScript_Clerk::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart MtSilver_PokemonCenter_1F_Items
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
MtSilver_PokemonCenter_1F_Items::
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_REVIVE
	.2byte ITEM_ELIXIR
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_NONE
	release
	end
