CeruleanCave_Tunnel_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, CeruleanCave_Tunnel_OnTransition
	.byte 0

@ The way in from Mt. Moon does not lead through 1F
CeruleanCave_Tunnel_OnTransition::
	setworldmapflag FLAG_WORLD_MAP_CERULEAN_CAVE_1F
	end
