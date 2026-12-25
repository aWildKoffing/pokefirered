Route19_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Route19_OnTransition
	.byte 0

@ Yang is on the beach once Koga is beaten. After his battle he stays until the map is reloaded.
Route19_OnTransition::
	setflag FLAG_TEMP_12
	goto_if_unset FLAG_DEFEATED_KOGA, Route19_EventScript_OnTransitionEnd
	goto_if_set FLAG_GOT_METAL_COAT_FROM_YANG, Route19_EventScript_OnTransitionEnd
	clearflag FLAG_TEMP_12
Route19_EventScript_OnTransitionEnd::
	end

Route19_EventScript_Yang::
	lock
	faceplayer
	goto_if_set FLAG_GOT_METAL_COAT_FROM_YANG, Route19_EventScript_YangRumor
	goto_if_defeated TRAINER_YANG_ROUTE19, Route19_EventScript_YangGiveMetalCoat
	msgbox Route19_Text_YangIntro
	trainerbattle_earlyrival TRAINER_YANG_ROUTE19, RIVAL_BATTLE_HEAL_AFTER, Route19_Text_YangDefeat, Route19_Text_YangVictory
	msgbox Route19_Text_YangPostBattle
Route19_EventScript_YangGiveMetalCoat::
	msgbox Route19_Text_YangTakeThis
	checkitemspace ITEM_METAL_COAT
	goto_if_eq VAR_RESULT, FALSE, Route19_EventScript_YangNoRoom
	giveitem_msg Route19_Text_ReceivedMetalCoatFromYang, ITEM_METAL_COAT
	setflag FLAG_GOT_METAL_COAT_FROM_YANG
	msgbox Route19_Text_YangGoodbye
	release
	end

Route19_EventScript_YangNoRoom::
	msgbox Route19_Text_YangNoRoom
	release
	end

Route19_EventScript_YangRumor::
	msgbox Route19_Text_YangRumor
	release
	end

Route19_EventScript_RouteSign::
	msgbox Route19_Text_RouteSign, MSGBOX_SIGN
	end
