MtSilver_Cave_3F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, MtSilver_Cave_3F_OnTransition
	.byte 0

MtSilver_Cave_3F_OnTransition::
	call KarateMaster_EventScript_OnTransition
	end
