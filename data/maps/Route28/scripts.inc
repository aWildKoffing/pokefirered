Route28_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Route28_OnTransition
	.byte 0

Route28_OnTransition::
	setworldmapflag FLAG_WORLD_MAP_ROUTE28
	end

Route28_EventScript_Sign::
	msgbox Route28_Text_Sign, MSGBOX_SIGN
	end
