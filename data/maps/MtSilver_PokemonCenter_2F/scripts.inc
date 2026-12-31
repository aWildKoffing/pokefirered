MtSilver_PokemonCenter_2F_MapScripts::
	.byte 0

MtSilver_PokemonCenter_2F_EventScript_HealingClerk::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart MtSilver_PokemonCenter_2F_HealingItems
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
MtSilver_PokemonCenter_2F_HealingItems::
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_MAX_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_ELIXIR
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_NONE
	release
	end

MtSilver_PokemonCenter_2F_EventScript_BallClerk::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart MtSilver_PokemonCenter_2F_BallItems
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
MtSilver_PokemonCenter_2F_BallItems::
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_DUSK_BALL
	.2byte ITEM_QUICK_BALL
	.2byte ITEM_TIMER_BALL
	.2byte ITEM_DIVE_BALL
	.2byte ITEM_PREMIER_BALL
	.2byte ITEM_LUXURY_BALL
	.2byte ITEM_NONE
	release
	end

MtSilver_PokemonCenter_2F_EventScript_CooltrainerF::
	msgbox MtSilver_PokemonCenter_2F_Text_IceOnUpperFloors, MSGBOX_NPC
	end
