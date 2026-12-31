MtSilver_Summit_MapScripts::
	.byte 0

MtSilver_Summit_EventScript_Sign::
	msgbox MtSilver_Summit_Text_Sign, MSGBOX_SIGN
	end

@ VAR_MAP_SCENE_CERULEAN_CITY_NICK is 2 or 3 once he has been battled in Cerulean City.
MtSilver_Summit_EventScript_Nick::
	lock
	faceplayer
	goto_if_defeated TRAINER_NICK_MT_SILVER, MtSilver_Summit_EventScript_NickPostBattle
	call_if_ge VAR_MAP_SCENE_CERULEAN_CITY_NICK, 2, MtSilver_Summit_EventScript_NickMetBefore
	call_if_lt VAR_MAP_SCENE_CERULEAN_CITY_NICK, 2, MtSilver_Summit_EventScript_NickNotMet
	msgbox MtSilver_Summit_Text_NickWantToBattle, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MtSilver_Summit_EventScript_NickDeclineBattle
	msgbox MtSilver_Summit_Text_NickAcceptBattle
	trainerbattle_earlyrival TRAINER_NICK_MT_SILVER, 0, MtSilver_Summit_Text_NickDefeat, MtSilver_Summit_Text_NickVictory
MtSilver_Summit_EventScript_NickPostBattle::
	msgbox MtSilver_Summit_Text_NickPostBattle
	release
	end

MtSilver_Summit_EventScript_NickMetBefore::
	msgbox MtSilver_Summit_Text_NickMetBefore
	return

MtSilver_Summit_EventScript_NickNotMet::
	msgbox MtSilver_Summit_Text_NickNotMet
	return

MtSilver_Summit_EventScript_NickDeclineBattle::
	msgbox MtSilver_Summit_Text_NickDeclineBattle
	release
	end
