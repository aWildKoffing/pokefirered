MtSilver_Cave_HotSpring_MapScripts::
	.byte 0

MtSilver_Cave_HotSpring_EventScript_Bathe::
	lockall
	fadescreen FADE_TO_WHITE
	special HealPlayerParty
	fadescreen FADE_FROM_WHITE
	msgbox MtSilver_Cave_HotSpring_Text_WarmedToTheBones
	setvar VAR_TEMP_1, 1
	releaseall
	end
