EventScript_OilRanOutInDarkCave::
	lockall
	animateflash 4
	setflashlevel 4
EventScript_OilRanOut::
	msgbox Text_OilRanOut, MSGBOX_SIGN
	end

Text_OilRanOut::
	.string "The LANTERN has run out of OIL…$"
