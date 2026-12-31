MtSilver_Exterior_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, MtSilver_Exterior_OnTransition
	.byte 0

MtSilver_Exterior_OnTransition::
	setworldmapflag FLAG_WORLD_MAP_MT_SILVER_EXTERIOR
	end

MtSilver_Exterior_EventScript_Sign::
	msgbox MtSilver_Exterior_Text_Sign, MSGBOX_SIGN
	end
