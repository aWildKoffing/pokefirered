CeladonCity_DepartmentStore_2F_MapScripts::
	.byte 0

CeladonCity_DepartmentStore_2F_EventScript_UnusedNPC::
	msgbox CeladonCity_DepartmentStore_2F_Text_SuperRepelMorePowerfulRepel, MSGBOX_NPC
	end

CeladonCity_DepartmentStore_2F_EventScript_Lass::
	msgbox CeladonCity_DepartmentStore_2F_Text_BuyReviveForLongOutings, MSGBOX_NPC
	end

CeladonCity_DepartmentStore_2F_EventScript_FloorSign::
	msgbox CeladonCity_DepartmentStore_2F_Text_FloorSign, MSGBOX_SIGN
	end

CeladonCity_DepartmentStore_2F_EventScript_ClerkItems::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart CeladonCity_DepartmentStore_2F_Items
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
CeladonCity_DepartmentStore_2F_Items::
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_TIMER_BALL
	.2byte ITEM_REPEAT_BALL
	.2byte ITEM_PREMIER_BALL
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_BURN_HEAL
	.2byte ITEM_ICE_HEAL
	.2byte ITEM_SUPER_REPEL
	.2byte ITEM_NONE
	release
	end

CeladonCity_DepartmentStore_2F_EventScript_ClerkTMs::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	setvar VAR_TEMP_1, 0
	call_if_set FLAG_BADGE01_GET, CeladonCity_DepartmentStore_2F_EventScript_CountBadge
	call_if_set FLAG_BADGE02_GET, CeladonCity_DepartmentStore_2F_EventScript_CountBadge
	call_if_set FLAG_BADGE03_GET, CeladonCity_DepartmentStore_2F_EventScript_CountBadge
	call_if_set FLAG_BADGE04_GET, CeladonCity_DepartmentStore_2F_EventScript_CountBadge
	call_if_set FLAG_BADGE05_GET, CeladonCity_DepartmentStore_2F_EventScript_CountBadge
	call_if_set FLAG_BADGE06_GET, CeladonCity_DepartmentStore_2F_EventScript_CountBadge
	call_if_set FLAG_BADGE07_GET, CeladonCity_DepartmentStore_2F_EventScript_CountBadge
	call_if_set FLAG_BADGE08_GET, CeladonCity_DepartmentStore_2F_EventScript_CountBadge
	goto_if_eq VAR_TEMP_1, 8, CeladonCity_DepartmentStore_2F_EventScript_ShopTMs8Badges
	goto_if_eq VAR_TEMP_1, 7, CeladonCity_DepartmentStore_2F_EventScript_ShopTMs7Badges
	goto_if_eq VAR_TEMP_1, 6, CeladonCity_DepartmentStore_2F_EventScript_ShopTMs6Badges
	goto_if_eq VAR_TEMP_1, 5, CeladonCity_DepartmentStore_2F_EventScript_ShopTMs5Badges
	goto_if_eq VAR_TEMP_1, 4, CeladonCity_DepartmentStore_2F_EventScript_ShopTMs4Badges
	pokemart CeladonCity_DepartmentStore_2F_TMs_Initial
	goto CeladonCity_DepartmentStore_2F_EventScript_ClerkTMsMoreLater
	end

CeladonCity_DepartmentStore_2F_EventScript_CountBadge::
	addvar VAR_TEMP_1, 1
	return

CeladonCity_DepartmentStore_2F_EventScript_ShopTMs4Badges::
	pokemart CeladonCity_DepartmentStore_2F_TMs_4Badges
	goto CeladonCity_DepartmentStore_2F_EventScript_ClerkTMsMoreLater
	end

CeladonCity_DepartmentStore_2F_EventScript_ShopTMs5Badges::
	pokemart CeladonCity_DepartmentStore_2F_TMs_5Badges
	goto CeladonCity_DepartmentStore_2F_EventScript_ClerkTMsMoreLater
	end

CeladonCity_DepartmentStore_2F_EventScript_ShopTMs6Badges::
	pokemart CeladonCity_DepartmentStore_2F_TMs_6Badges
	goto CeladonCity_DepartmentStore_2F_EventScript_ClerkTMsMoreLater
	end

CeladonCity_DepartmentStore_2F_EventScript_ShopTMs7Badges::
	pokemart CeladonCity_DepartmentStore_2F_TMs_7Badges
	goto CeladonCity_DepartmentStore_2F_EventScript_ClerkTMsMoreLater
	end

CeladonCity_DepartmentStore_2F_EventScript_ShopTMs8Badges::
	pokemart CeladonCity_DepartmentStore_2F_TMs_8Badges
	msgbox Text_PleaseComeAgain
	release
	end

CeladonCity_DepartmentStore_2F_EventScript_ClerkTMsMoreLater::
	msgbox CeladonCity_DepartmentStore_2F_Text_GetNewTMsEverySoOften
	release
	end

	@ Each badge count adds its TMs to the top of the list and falls through to the older ones
	.align 2
CeladonCity_DepartmentStore_2F_TMs_8Badges::
	.2byte ITEM_TM26
	.2byte ITEM_TM50
	.2byte ITEM_TM01
CeladonCity_DepartmentStore_2F_TMs_7Badges::
	.2byte ITEM_TM38
	.2byte ITEM_TM14
	.2byte ITEM_TM25
	.2byte ITEM_TM22
	.2byte ITEM_TM11
	.2byte ITEM_TM18
	.2byte ITEM_TM07
	.2byte ITEM_TM37
CeladonCity_DepartmentStore_2F_TMs_6Badges::
	.2byte ITEM_TM29
	.2byte ITEM_TM36
	.2byte ITEM_TM06
	.2byte ITEM_TM04
	.2byte ITEM_TM08
CeladonCity_DepartmentStore_2F_TMs_5Badges::
	.2byte ITEM_TM19
	.2byte ITEM_TM40
	.2byte ITEM_TM47
	.2byte ITEM_TM17
	.2byte ITEM_TM27
	.2byte ITEM_TM21
CeladonCity_DepartmentStore_2F_TMs_4Badges::
	.2byte ITEM_TM42
	.2byte ITEM_TM34
	.2byte ITEM_TM03
	.2byte ITEM_TM39
	.2byte ITEM_TM10
	.2byte ITEM_TM46
CeladonCity_DepartmentStore_2F_TMs_Initial::
	.2byte ITEM_TM05
	.2byte ITEM_TM15
	.2byte ITEM_TM28
	.2byte ITEM_TM31
	.2byte ITEM_TM43
	.2byte ITEM_TM44
	.2byte ITEM_TM45
	.2byte ITEM_NONE
	release
	end
