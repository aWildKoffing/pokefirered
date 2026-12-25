"""Settings of the characters whose map sprites and credits run player_characters.py makes. README.md explains each one.

Numbers on the right of a `:` or in a tuple of colours are palette positions of the new sprites.
Rows count from 0 at the top of a 32 pixel high frame. Facings: D down, U up, L left.
"""

CHARACTERS = {
    'youngster': dict(
        source='youngster',
        background='npc_blue',
        positions={5: 5, 6: 8, 7: 13, 13: 14, 8: 11, 9: 12, 10: 14, 11: 11, 12: 12},
        colors={5: (246, 205, 98), 8: (205, 164, 65), 13: (131, 98, 41), 14: (66, 49, 49), 11: (90, 164, 230), 12: (41, 115, 172)},
        head=dict(last_row=22, lower_by=0),
        shirt=(11, 12), outline=12,
        legs=[(28, 8, 13), (29, 2, 3), (32, 2, 3)],  # shorts, then bare legs
        credits=dict(
            body='red', shirt=(11, 12, 12), legs=(1, 5, 6), pack=(10, 8), shorts=True,
            red_head=dict(cap=(1, 5, 13), hair=7),
            colors={1: (246, 213, 123), 2: (255, 230, 197), 3: (230, 189, 156), 4: (123, 90, 82), 5: (213, 172, 82), 6: (172, 131, 57),
                    7: (66, 49, 49), 11: (90, 164, 230), 12: (41, 115, 172), 13: (66, 49, 49), 14: (98, 74, 66)}),
    ),
    'scientist': dict(
        source='scientist',
        background='npc_white',
        positions={5: 5, 6: 8, 7: 13, 14: 9, 11: 10, 12: 14, 13: 13, 8: 11, 9: 12, 10: 12},
        colors={5: (140, 148, 189), 8: (98, 107, 148), 13: (49, 57, 90), 14: (139, 139, 156), 11: (98, 123, 189), 12: (57, 65, 123)},
        body=[dict(from_row=24, positions={5: 11, 6: 11, 7: 12}),  # his shirt has the colours of his hair
              dict(from_row=28, positions={13: 12})],
        head=dict(last_row=21, lower_by=1),
        shirt=(9, 10), outline=14,
        legs=[(27, 9, 10), (29, 11, 12), (32, 4, 4)],  # coat, trousers, shoes
        credits=dict(
            body='red', shirt=(9, 10, 10), legs=(11, 12, 7), pack=(10, 8),
            colors={1: (148, 156, 197), 2: (255, 222, 205), 3: (222, 180, 148), 4: (106, 74, 74), 5: (106, 115, 156), 6: (74, 82, 123),
                    7: (41, 49, 82), 11: (98, 123, 197), 12: (57, 74, 148), 13: (41, 49, 82), 14: (255, 255, 255)},
            head_at=(14, -1), head='''
....OOOOOO.......
..OOMMLLMMOO.....
.OMLLMMLMMMMO....
.OMMMMLMMMMMMO...
OMLMMMMMMMMMDO...
OMMLMMMLMMMDDO...
OMMMMOMMMMDDDO...
OOOssOMMOMDDDO...
..sssssOMsOMDO...
..kkkkkkkssDDO...
..kwkssstsuDDO...
.sskkssttstuO....
..sssssttuu......
..uussttu........
...ussttkkk......'''),
    ),
    'hiker': dict(
        source='hiker',
        background='npc_white',
        positions={5: 5, 6: 8, 7: 13, 8: 11, 9: 12, 11: 11, 12: 12, 14: 11, 13: 14, 10: 12},
        colors={5: (213, 197, 131), 8: (156, 139, 82), 13: (82, 66, 41), 14: (123, 123, 139), 11: (115, 189, 197), 12: (65, 131, 148)},
        body=[dict(from_row=22, facing='U', columns=(4, 11), positions={8: 10, 9: 14, 10: 15, 1: 9}),  # rucksack
              dict(from_row=22, facing='L', columns=(9, 15), positions={8: 10, 9: 14, 10: 15, 1: 9})],
        head=dict(last_row=22, lower_by=1, hair=(5, 8, 13), hair_last_row=23, hair_columns={'L': (0, 8)}),
        shirt=(11, 12), pack=(10, 14),
        legs=[(32, 8, 13)],
        credits=dict(
            body='red', shirt=(11, 12, 12), legs=(1, 5, 6), pack=(10, 8),
            colors={1: (222, 205, 139), 2: (246, 222, 197), 3: (213, 180, 156), 4: (106, 74, 66), 5: (180, 164, 106), 6: (131, 90, 57),
                    7: (74, 57, 41), 11: (115, 189, 197), 12: (65, 139, 156), 13: (74, 57, 41), 14: (131, 90, 57)},
            head_at=(12, -1), head='''
........OOOOOO......
......OOLLLLMMOO....
.....OLLLLLMMMMO....
.....OLLLLMMMMMMO...
....ODDDDDDDDDDDO...
..OOLLLLLLLLMMMMMOOO
..OMMMMMMMMMMMMMMMMO
...OOOOHHHOOHHHHOOO.
....uuwksHHHHHHh....
...ussssstHHHhHhh...
....sssHHHHHHHhhh...
....HHHHHHHHHhhh....
....hHHhHHHhhhh.....
.....hHHHHhhhk......
......hhhhkkk.......'''),
    ),
    'lass': dict(
        source='lass',
        background='npc_blue',
        positions={5: 5, 6: 5, 7: 8, 13: 13, 11: 11, 12: 12, 8: 9, 9: 10, 10: 14, 14: 9},
        colors={5: (222, 148, 82), 8: (164, 98, 57), 13: (90, 57, 49), 14: (65, 82, 131), 11: (74, 180, 222), 12: (41, 115, 172)},
        body=[dict(from_row=27, positions={9: 11, 10: 12})],  # skirt
        head=dict(last_row=22, lower_by=0, hair=(5, 8, 13, 11, 12), hair_last_row=25),
        shirt=(9, 10),
        legs=[(28, 11, 12), (29, 2, 3), (32, 2, 13)],
        credits=dict(
            body='leaf', shirt=(9, 10, 8), skirt=(11, 12), socks=(10, 8, 9),
            colors={1: (230, 164, 98), 2: (255, 222, 205), 3: (222, 164, 148), 4: (123, 90, 82), 5: (189, 115, 66), 6: (140, 82, 49),
                    7: (65, 74, 115), 11: (74, 180, 222), 12: (41, 115, 172), 13: (74, 49, 41), 14: (255, 255, 255)},
            head_at=(16, 3), head='''
.....OOOOOO.......
...OOMMLLMMOO.....
..OMMLLMMMMMMO....
.OMMLLMMMABMMMO...
.OMMMMMMMBAMMMO...
.OMMMOMMMMMMMMMO..
.OMOOOMMOMMMMMMO..
..OttsMOMMMMDMMO..
..ussstOMMMDDMMO..
..uwkstOMMMDMMDO..
.sssssttOMMDMDDO..
..ssssttOMDMDMDO..
..uusttuODMDDDO...
...ussttuODODO....
....uttkk.O.O.....'''),
    ),
    'cooltrainer_f': dict(
        source='cooltrainer_f',
        background='npc_blue',
        positions={8: 5, 9: 13, 10: 8, 11: 11, 12: 12, 13: 14},
        colors={5: (180, 148, 238), 13: (115, 90, 197), 8: (66, 57, 99), 14: (74, 49, 49), 11: (238, 98, 74), 12: (189, 49, 57)},
        head=dict(last_row=22, lower_by=0, hair=(5, 13, 8), hair_last_row=23),
        shirt=(11, 12), outline=14,
        legs=[(28, 8, 14), (29, 2, 3), (32, 2, 8)],
        touch_up={'credits': [(1, 50, 36, 8)]},
        credits=dict(
            body='leaf', shirt=(11, 12, 7), skirt=(8, 7), socks=(3, 4, 2),
            colors={1: (205, 164, 255), 2: (255, 222, 205), 3: (222, 164, 148), 4: (123, 90, 82), 5: (156, 115, 205), 6: (115, 74, 164),
                    7: (49, 65, 90), 11: (238, 131, 98), 12: (205, 57, 82), 13: (66, 41, 99), 14: (255, 255, 255)},
            head_at=(16, 3), head='''
.....OOOOOO..OOOO......
...OOLLMMMMOOMLMMOO....
..OMLLMMMMMMwMMLLMMO...
.OMLMMMMMMMMgMMMLMMMO..
.OMMMMMMMMMDOMMMMMMDO..
.OMMOMMMMMDDO.OMMMMDDO.
.OMOOMMOMMDO...OMMMDDO.
..OttOMOMMDO....OMMDDO.
..ussstMODDO....OMMDO..
..uwksttODO.....OMDO...
.sssssttuO.......OO....
..ssssttu..............
..uussttu..............
...ussttu..............
....uttkk..............'''),
    ),
    'beauty': dict(
        source='beauty',
        background='npc_blue',
        positions={5: 5, 6: 8, 7: 13, 13: 14, 14: 9, 8: 9, 10: 10, 11: 11, 12: 12},
        colors={5: (246, 230, 148), 8: (222, 189, 98), 13: (156, 123, 57), 14: (98, 74, 49), 11: (164, 156, 230), 12: (115, 106, 189)},
        body=[dict(from_row=26, positions={13: 12})],
        head=dict(last_row=21, lower_by=1, hair=(5, 8, 13, 14), hair_last_row=25),
        shirt=(9, 10), sleeves=(2, 3),
        legs=[(28, 11, 12), (29, 2, 3), (32, 2, 10)],
        touch_up={'credits': [(1, 50, 36, 8)]},
        credits=dict(
            body='leaf', shirt=(9, 10, 8), skirt=(11, 12), socks=(3, 4, 2),
            colors={1: (255, 246, 180), 2: (255, 222, 205), 3: (222, 164, 148), 4: (123, 90, 82), 5: (230, 205, 115), 6: (189, 156, 74),
                    7: (90, 82, 148), 11: (172, 164, 238), 12: (123, 115, 197), 13: (115, 90, 41), 14: (255, 255, 255)},
            head_at=(16, 3), head='''
.....OOOOOO........
...OOLLLMMMOO......
..OMLLMMMMMMMO.....
.OMLMMMMMMLMMMO....
.OMMMMMMMLLMMMMO...
.OMMMOMMMMMMMMMO...
.OMOOOMMOMMMMMMMO..
..OttsMOMMMMMDMMO..
..ussstOMMMMDMMMMO.
..uwkstOMMMDDMMDMO.
.sssssttOMMMDMMDDO.
..ssssttOMMMDMDDMMO
..uusttuOMMDDMDDMO.
...ussttuOMDMMDDDO.
....uttkkOMDMDDMO..
..........OMDMDDO..
...........OMDDO...
............OOO....'''),
    ),
    'battle_girl': dict(
        source='battle_girl',
        background='npc_white',
        positions={5: 5, 6: 8, 7: 13, 8: 11, 9: 12, 10: 14, 14: 9, 11: 10, 12: 14, 13: 14},
        colors={5: (123, 164, 222), 8: (65, 98, 164), 13: (41, 49, 90), 14: (90, 33, 41), 11: (255, 139, 57), 12: (205, 82, 24)},
        head=dict(last_row=22, lower_by=0, hair=(5, 8, 13), hair_last_row=23),
        shirt=(11, 12), sleeves=(2, 3), outline=12,
        legs=[(28, 12, 14), (29, 2, 3), (32, 2, 8)],
        touch_up={'credits': [(1, 50, 36, 8)]},
        credits=dict(
            body='leaf', shirt=(11, 12, 7), skirt=(11, 12), socks=(3, 4, 2),
            colors={1: (123, 164, 222), 2: (255, 222, 205), 3: (222, 164, 148), 4: (123, 90, 82), 5: (74, 115, 172), 6: (49, 74, 123),
                    7: (49, 57, 98), 11: (255, 156, 66), 12: (222, 98, 16), 13: (33, 41, 74), 14: (255, 255, 255)},
            head_at=(16, 2), head='''
...............OOOO....
.....OOOOOO..OOMLMMOO..
...OOLLMMMMOALLMMMMMMOO
..OMLLMMMMMMAMMLMMDDOO.
.OMLMMMMMMMMBOMMMMMMMO.
.OMMMMMMMMMDO.OOMMDDOO.
.OMMOMMMMMDDO...ODDMO..
.OMOOMMOMMDO.....OOO...
..OttOMOMMDO...........
..ussstMODDO...........
..uwksttODO............
.sssssttuO.............
..ssssttu..............
..uussttu..............
...ussttu..............
....uttkk..............'''),
    ),
}
