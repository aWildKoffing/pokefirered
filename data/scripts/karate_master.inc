@ Karate Master Koichi, training in Mt. Silver (MtSilver_Cave_3F) with the Hitmon that the player did not choose in
@ the Fighting Dojo.
@ To move him to another map:
@  - move his object event, which uses KarateMaster_EventScript_Koichi and FLAG_TEMP_A
@  - move the item ball LOCALID_KOICHI_EXPERT_BELT to the same tile. It appears when he leaves
@  - call KarateMaster_EventScript_OnTransition in that map's OnTransition script, and remove the old call
KarateMaster_EventScript_OnTransition::
	call_if_unset FLAG_GOT_HITMON_FROM_DOJO, KarateMaster_EventScript_HideKoichi
	call_if_set FLAG_GOT_HITMON_FROM_KOICHI_REMATCH, KarateMaster_EventScript_HideKoichi
	call_if_unset FLAG_GOT_HITMON_FROM_KOICHI_REMATCH, KarateMaster_EventScript_HideExpertBelt
	return

KarateMaster_EventScript_HideKoichi::
	setflag FLAG_TEMP_A
	return

KarateMaster_EventScript_HideExpertBelt::
	setflag FLAG_HIDE_KOICHI_EXPERT_BELT
	return

KarateMaster_EventScript_Koichi::
	lock
	faceplayer
	setvar VAR_TEMP_1, SPECIES_HITMONLEE
	call_if_set FLAG_TOOK_HITMONLEE_FROM_DOJO, KarateMaster_EventScript_SetHitmonchan
	bufferspeciesname STR_VAR_1, VAR_TEMP_1
	goto_if_defeated TRAINER_KOICHI_REMATCH_HITMONLEE, KarateMaster_EventScript_GiveHitmon
	goto_if_defeated TRAINER_KOICHI_REMATCH_HITMONCHAN, KarateMaster_EventScript_GiveHitmon
	msgbox KarateMaster_Text_Challenge, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, KarateMaster_EventScript_DeclinedBattle
	closemessage
	call_if_eq VAR_TEMP_1, SPECIES_HITMONLEE, KarateMaster_EventScript_BattleHitmonlee
	call_if_eq VAR_TEMP_1, SPECIES_HITMONCHAN, KarateMaster_EventScript_BattleHitmonchan
	goto KarateMaster_EventScript_GiveHitmon
	end

KarateMaster_EventScript_SetHitmonchan::
	setvar VAR_TEMP_1, SPECIES_HITMONCHAN
	return

KarateMaster_EventScript_DeclinedBattle::
	msgbox KarateMaster_Text_DeclinedBattle
	release
	end

KarateMaster_EventScript_BattleHitmonlee::
	trainerbattle_no_intro TRAINER_KOICHI_REMATCH_HITMONLEE, KarateMaster_Text_Defeat
	return

KarateMaster_EventScript_BattleHitmonchan::
	trainerbattle_no_intro TRAINER_KOICHI_REMATCH_HITMONCHAN, KarateMaster_Text_Defeat
	return

@ If the party and the boxes are full, he offers it again the next time.
KarateMaster_EventScript_GiveHitmon::
	bufferspeciesname STR_VAR_1, VAR_TEMP_1
	msgbox KarateMaster_Text_TakeHitmon
	givemon VAR_TEMP_1, 72
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PARTY, KarateMaster_EventScript_ReceivedHitmonParty
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PC, KarateMaster_EventScript_ReceivedHitmonPC
	goto EventScript_NoMoreRoomForPokemon
	end

KarateMaster_EventScript_ReceivedHitmonParty::
	call KarateMaster_EventScript_ReceivedHitmon
	goto_if_eq VAR_RESULT, NO, KarateMaster_EventScript_LeaveExpertBelt
	call EventScript_GetGiftMonPartySlot
	call EventScript_ChangePokemonNickname
	goto KarateMaster_EventScript_LeaveExpertBelt
	end

KarateMaster_EventScript_ReceivedHitmonPC::
	call KarateMaster_EventScript_ReceivedHitmon
	goto_if_eq VAR_RESULT, NO, KarateMaster_EventScript_TransferredHitmonToPC
	call EventScript_NameReceivedBoxMon
KarateMaster_EventScript_TransferredHitmonToPC::
	call EventScript_TransferredToPC
	goto KarateMaster_EventScript_LeaveExpertBelt
	end

KarateMaster_EventScript_ReceivedHitmon::
	setflag FLAG_GOT_HITMON_FROM_KOICHI_REMATCH
	textcolor NPC_TEXT_COLOR_NEUTRAL
	playfanfare MUS_LEVEL_UP
	message SaffronCity_Dojo_Text_ReceivedMonFromKarateMaster
	waitmessage
	waitfanfare
	msgbox Text_GiveNicknameToThisMon, MSGBOX_YESNO
	return

KarateMaster_EventScript_LeaveExpertBelt::
	textcolor NPC_TEXT_COLOR_MALE
	msgbox KarateMaster_Text_LeaveExpertBelt
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject VAR_LAST_TALKED
	addobject LOCALID_KOICHI_EXPERT_BELT
	clearflag FLAG_HIDE_KOICHI_EXPERT_BELT
	playse SE_EXIT
	delay 25
	fadescreen FADE_FROM_BLACK
	release
	end

KarateMaster_EventScript_ItemExpertBelt::
	finditem ITEM_EXPERT_BELT
	end

KarateMaster_Text_Challenge::
	.string "Grunt!\n"
	.string "So you have found me!\p"
	.string "Since I left my DOJO, {STR_VAR_1}\n"
	.string "and I have done nothing but train!\p"
	.string "Will you face us once more?$"

KarateMaster_Text_DeclinedBattle::
	.string "Then do not disturb my training!$"

KarateMaster_Text_Defeat::
	.string "Hwa!\n"
	.string "Magnificent!$"

KarateMaster_Text_TakeHitmon::
	.string "Indeed, I have lost again!\p"
	.string "But I gave it everything, and I\n"
	.string "feel no dishonor.\p"
	.string "{STR_VAR_1} has found a TRAINER\n"
	.string "worthy of it. Please, take it!$"

KarateMaster_Text_LeaveExpertBelt::
	.string "Now I will begin my training anew,\n"
	.string "from nothing!\p"
	.string "I have no more need of this belt.\n"
	.string "Hwaaa!$"
