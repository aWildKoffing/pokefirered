#!/usr/bin/env python3
"""Rigged tests for pokefirered: playtest.py plus commands that change the game's memory.

For checking that a rule or screen works in a state that is slow to reach by playing. A result says
nothing about difficulty, pacing or money: use playtest.py for those. Read the skill
.claude/skills/rigged-testing/SKILL.md first.

Usage: rig.py [-s SESSION] COMMAND [COMMAND ...]

  sav FILE            start from any .sav, also one of a playtest run (it is only read)
  record NAME         start a folder, playtests/rigged/NAME; each session but `main` gets a subfolder
  mon N|NAME F=V ...  change a party member, and the Pokemon in play if it is that one
  foe F=V ...         change the opponent in play (foe2: the second one in a double battle)
                      F=V: hp=12, hp=5%, hp=900/900 (with the maximum), status=none|sleep|poison|
                      toxic|burn|freeze|paralysis, atk= def= spe= spa= spd=, and level=
                      (party only, outside battle: also sets experience and stats, and heals)
  give ITEM[*N]       put an item in the bag: give HYPER_POTION*5
  money N             set the money
  flag NAME [on|off]  read or set a flag from include/constants/flags.h
  var NAME [N]        read or set a variable from include/constants/vars.h
  warp MAP X,Y        save in-game, and continue from that tile
  peek WHERE OFFSET N          read N bytes; WHERE is a symbol, an address, sb1, sb2 or storage
  poke WHERE OFFSET HEXBYTES   write bytes, for everything else

RIG_BUILD=DIR runs the pokefirered.gba and .elf in DIR, such as a copy of the build before a change.

Every change is logged as RIGGED. All commands of playtest.py work too:
"""
import contextlib, ctypes, io, os, re, struct, subprocess, sys

import playtest as pt

NORMAL_RUNS = pt.RUNS
pt.OUT = os.path.join(pt.ROOT, 'build', 'rig')
pt.RUNS = os.path.join(pt.RUNS, 'rigged')
if os.environ.get('RIG_BUILD'):
    pt.ROM, pt.ELF = (os.path.join(os.path.abspath(os.environ['RIG_BUILD']), 'pokefirered' + end) for end in ('.gba', '.elf'))

STATUS = {'none': 0, 'sleep': 3, 'poison': 8, 'burn': 0x10, 'freeze': 0x20, 'paralysis': 0x40, 'toxic': 0x80}
STATS = ('atk', 'def', 'spe', 'spa', 'spd')  # in this order in every struct
POCKETS = {1: (0x310, 42), 2: (0x3B8, 30), 3: (0x430, 13), 4: (0x464, 58), 5: (0x54C, 43)}  # as in Game.pockets
SAVE_FLAGS = 0xEE0


def constant(header, name):
    """The value of a #define, worked out by the preprocessor."""
    out = subprocess.run(['gcc', '-E', '-P', '-I' + os.path.join(pt.ROOT, 'include'), '-'], text=True, capture_output=True,
                         input=f'#include "constants/{header}.h"\n{name}\n').stdout.strip().splitlines()[-1]
    if not re.fullmatch(r'[\s0-9a-fA-FxX+*()|<-]+', out) or not re.search(r'\d', out):
        raise pt.Stop(f'no {name} in include/constants/{header}.h')
    return eval(out)


class Rig(pt.Game):
    rigged = True

    def folder(self, *parts):
        """Like Game.folder, but every session logs into the run folder."""
        with contextlib.suppress(OSError):
            run = open(os.path.join(pt.OUT, 'run')).read().strip()
            path = os.path.join(pt.RUNS, run, *([] if self.session == 'main' else [self.session]), *parts)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            return path
        return super().folder(*parts)

    def write(self, where, data, offset=0):
        addr = self.sym[where] if isinstance(where, str) else where
        self.lib.pt_write(ctypes.c_void_p(self.core), ctypes.c_uint32(addr + offset), data, len(data))

    def put(self, fmt, where, offset, *values):
        self.write(where, struct.pack('<' + fmt, *values), offset)

    def place(self, where):
        blocks = {'sb1': 'gSaveBlock1Ptr', 'sb2': 'gSaveBlock2Ptr', 'storage': 'gPokemonStoragePtr'}
        if where in blocks:
            return self.get('I', blocks[where])
        if where in self.sym:
            return self.sym[where]
        if where[0].isdigit():
            return int(where, 0)
        raise pt.Stop('no symbol ' + where)

    # --- Pokemon ---
    def set_level(self, slot, level):
        """Level, experience and stats belong together, as in CalculateMonStats (src/pokemon.c)."""
        if not 1 <= level <= 100:
            raise pt.Stop('level must be 1-100')
        base = self.sym['gPlayerParty'] + slot * 100
        raw = self.mem(base, 100)
        pid, owner = struct.unpack_from('<II', raw)
        data = bytearray(struct.pack('<12I', *(w ^ pid ^ owner for w in struct.unpack_from('<12I', raw, 32))))
        at = {k: 12 * n for n, k in enumerate(pt.SUBSTRUCTS[pid % 24])}
        species = struct.unpack_from('<H', data, at['G'])[0]
        info = self.mem('gSpeciesInfo', 28, species * 28)
        struct.pack_into('<I', data, at['G'] + 4, self.get('I', 'gExperienceTables', (info[19] * 101 + level) * 4))
        ivs = struct.unpack_from('<I', data, at['M'] + 4)[0]
        value = lambda i: (2 * info[i] + (ivs >> 5 * i & 31) + data[at['E'] + i] // 4) * level // 100
        nature = self.get('5b', 'sNatureStatTable', pid % 25 * 5)
        stats = [(value(i + 1) + 5) * (10 + n) // 10 for i, n in enumerate(nature)]
        top = 1 if self.text(self.mem('gSpeciesNames', 11, species * 11)) == 'SHEDINJA' else value(0) + level + 10
        self.put('H', base, 28, sum(struct.unpack('<24H', data)) & 0xFFFF)  # the checksum; a wrong one makes a Bad Egg
        self.put('12I', base, 32, *(w ^ pid ^ owner for w in struct.unpack('<12I', data)))
        self.put('B', base, 84, level)
        self.put('7H', base, 86, top, top, *stats)

    def change(self, party, slot, battler, fields):
        """Set fields of a party member, and of its copy in battle if it is in play."""
        fields = dict(f.lower().split('=', 1) for f in fields)
        unknown = set(fields) - {'hp', 'status', 'level', *STATS}
        if unknown or not fields:
            raise pt.Stop('set hp, status, level, ' + ', '.join(STATS))
        base, live = self.sym[party] + slot * 100, None if battler is None else self.sym['gBattleMons'] + battler * 0x58
        if self.in_battle() and not self.get('H', base, 86):  # HP would bring it back between two opponents
            return print('  not changed: that Pokemon has fainted')
        if 'level' in fields:
            if party != 'gPlayerParty' or self.in_battle():
                raise pt.Stop('level works for the party only, outside battle')
            self.set_level(slot, int(fields['level']))
        if 'hp' in fields:
            hp, _, top = fields['hp'].partition('/')
            top = int(top) if top else self.get('H', base, 88)
            hp = max(1, top * int(hp[:-1]) // 100) if hp.endswith('%') else int(hp)
            if not 0 <= hp <= top or not hp and self.in_battle():
                raise pt.Stop(f'hp must be 1-{top}' + ('; let an attack do the fainting' if not hp else ''))
            self.put('HH', base, 86, hp, top)
            if live:
                self.put('H', live, 0x28, hp)
                self.put('H', live, 0x2C, top)
        if 'status' in fields:
            if fields['status'] not in STATUS:
                raise pt.Stop('status is one of ' + ', '.join(STATUS))
            self.put('I', base, 80, STATUS[fields['status']])
            if live:
                self.put('I', live, 0x4C, STATUS[fields['status']])
        for i, stat in enumerate(STATS):
            if stat in fields:
                self.put('H', base, 90 + 2 * i, int(fields[stat]))
                if live:
                    self.put('H', live, 2 + 2 * i, int(fields[stat]))

    def in_play(self, side):
        """{party slot: battler} for the player (0) or the opponent (1)."""
        if not self.in_battle():
            return {}
        count = 2 if self.get('I', 'gBattleTypeFlags') & 1 else 1
        return {self.get('H', 'gBattlerPartyIndexes', b * 2): b for b in range(side, side + 2 * count, 2)}

    # --- save data ---
    def give(self, name, count):
        number = constant('items', 'ITEM_' + name)
        offset, size = POCKETS[self.get('B', 'gItems', number * 44 + 26)]
        save, key = self.place('sb1'), self.get('I', self.place('sb2'), 0xF20) & 0xFFFF
        slots = [self.get('H', save, offset + i * 4) for i in range(size)]
        i = slots.index(number) if number in slots else slots.index(0) if 0 in slots else None
        if i is None:
            raise pt.Stop('that pocket is full')
        self.put('HH', save, offset + i * 4, number, count ^ key)

    def flag_at(self, name):
        number = constant('flags', name)
        if number >= 0x4000:
            raise pt.Stop(name + ' is not kept in the save')
        return self.place('sb1') + SAVE_FLAGS + number // 8, 1 << number % 8

    def var_at(self, name):
        number = constant('vars', name) - 0x4000
        if not 0 <= number <= 0xFF:
            raise pt.Stop(name + ' is not kept in the save')
        return self.place('sb1') + SAVE_FLAGS + (constant('flags', 'FLAGS_COUNT') + 7) // 8 + number * 2

    def warp(self, name, spot):
        if not self.free():
            raise pt.Stop('warp needs control on a map')
        ids, (x, y) = self.find_map(name), spot
        self.put('bbbxhh', self.place('sb1'), 0xC, *ids, -1, x, y)  # continueGameWarp, used because of the bit below
        self.put('B', self.place('sb2'), 9, self.get('B', self.place('sb2'), 9) | 1)
        path = os.path.join(pt.OUT, self.session + '-warp.sav')
        with contextlib.redirect_stdout(io.StringIO()):
            self.save_game(path)
        self.lib.pt_load_sav(self.core, path.encode())
        self.resume()
        if self.map_id() != ids:
            raise pt.Stop(f'the warp failed: now on {self.map_name(self.map_id())}')
        print('now at', self.map_name(ids), self.player()[:2])


def outside(path):
    """Whether a file named by the user would land in a normal playtest run."""
    path, runs = os.path.realpath(path), os.path.realpath(NORMAL_RUNS)
    return path.startswith(runs + os.sep) and not path.startswith(os.path.join(runs, 'rigged') + os.sep)


playtest_execute = pt.execute


def execute(g, line):
    cmd, *args = line.split()
    if cmd == 'peek':
        return print(g.mem(g.place(args[0]) + int(args[1], 0), int(args[2], 0)).hex(' '))
    if cmd == 'flag' and len(args) == 1:
        at, bit = g.flag_at(args[0])
        return print(args[0], 'on' if g.get('B', at) & bit else 'off')
    if cmd == 'var' and len(args) == 1:
        return print(args[0], g.get('H', g.var_at(args[0])))
    if cmd == 'mon':
        slot = g.slot_of(args[0])
        g.change('gPlayerParty', slot, g.in_play(0).get(slot), args[1:])
    elif cmd in ('foe', 'foe2'):
        foes = [(s, b) for s, b in g.in_play(1).items() if b == (3 if cmd == 'foe2' else 1)]
        if not foes:
            raise pt.Stop('no such opponent in play')
        g.change('gEnemyParty', *foes[0], args)
    elif cmd == 'give':
        name, _, count = args[0].partition('*')
        g.give(name.upper(), int(count or 1))
    elif cmd == 'money':
        g.put('I', g.place('sb1'), 0x290, int(args[0]) ^ g.get('I', g.place('sb2'), 0xF20))
    elif cmd == 'flag':
        at, bit = g.flag_at(args[0])
        old = g.get('B', at)
        g.put('B', at, 0, {'on': old | bit, 'off': old & ~bit}[args[1]])
    elif cmd == 'var':
        g.put('H', g.var_at(args[0]), 0, int(args[1], 0))
    elif cmd == 'warp':
        g.warp(args[0], tuple(int(v) for v in args[1].split(',')))
    elif cmd == 'poke':
        g.write(g.place(args[0]), bytes.fromhex(args[2]), int(args[1], 0))
    else:
        if cmd in ('save', 'writesav', 'shot') and args and '/' in args[0] and outside(args[0]):
            raise pt.Stop('a rigged test must not write into a playtest run')
        if cmd == 'record' and not re.fullmatch(r'[\w.-]*\w[\w.-]*', args[0]):
            raise pt.Stop('give a plain folder name')
        return playtest_execute(g, line)
    g.note('RIGGED: ' + line)


if __name__ == '__main__':
    pt.__doc__ = __doc__ + pt.__doc__.split('\n\n', 2)[2]
    pt.Game, pt.execute = Rig, execute
    pt.main()
