#!/usr/bin/env python3
"""Design a trainer's team from this game's own species, moves and types. See README.md.

  python3 tools/npc_characters/teams.py trainers MAP ...
  python3 tools/npc_characters/teams.py learn SPECIES LEVEL
  python3 tools/npc_characters/teams.py check SPECIES:LEVEL:MOVE,MOVE,... ...
  python3 tools/npc_characters/teams.py suggest LEVEL [--with SPECIES ...] [--not SPECIES ...] [--size N] [--unused-below LEVEL]

Run it from the root of the repo. It judges types, moves and stats, not how hard a battle is: play it.
"""
import argparse
import itertools
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

DATA = Path('src/data/pokemon')
SCRIPTS = Path('data/scripts/trainers.inc')
STATS = ('HP', 'Attack', 'Defense', 'SpAttack', 'SpDefense', 'Speed')
IMMUNE = {'LEVITATE': 'GROUND', 'VOLT_ABSORB': 'ELECTRIC', 'WATER_ABSORB': 'WATER', 'FLASH_FIRE': 'FIRE'}
WEAK_MOVE = 40  # moves below this power do not count as coverage


class Game:
    def __init__(self):
        read = lambda path: Path(path).read_text()
        self.moves = {}
        for match in re.finditer(r'\[MOVE_(\w+)\]\s*=\s*\{(.*?)\n\s*\}', read('src/data/battle_moves.h'), re.S):
            field = lambda name: (re.search(rf'\.{name}\s*=\s*(\w+)', match[2]) or [0, '0'])[1]
            self.moves[match[1]] = {'power': int(field('power')), 'type': field('type').removeprefix('TYPE_'),
                                    'split': field('split').removeprefix('MOVE_SPLIT_').lower()}

        learnsets = {match[1]: [(int(level), move) for level, move in re.findall(r'LEVEL_UP_MOVE\(\s*(\d+),\s*MOVE_(\w+)\)', match[2])]
                     for match in re.finditer(r's(\w+)LevelUpLearnset\[\] = \{(.*?)\};', read(DATA / 'level_up_learnsets.h'), re.S)}
        pointers = dict(re.findall(r'\[SPECIES_(\w+)\]\s*=\s*s(\w+)LevelUpLearnset', read(DATA / 'level_up_learnset_pointers.h')))
        self.species = {}
        for match in re.finditer(r'\[SPECIES_(\w+)\]\s*=\s*\{\n(.*?)\n    \}', read(DATA / 'species_info.h'), re.S):
            types = re.search(r'\.types\s*=\s*\{\s*TYPE_(\w+),\s*TYPE_(\w+)', match[2])
            abilities = re.search(r'\.abilities\s*=\s*\{\s*ABILITY_(\w+),\s*ABILITY_(\w+)', match[2])
            if types:
                self.species[match[1]] = {
                    'types': list(dict.fromkeys(types.groups())),
                    'stats': [int((re.search(rf'\.base{stat}\s*=\s*(\d+)', match[2]) or [0, 0])[1]) for stat in STATS],
                    'abilities': [ability for ability in dict.fromkeys(abilities.groups()) if ability != 'NONE'] if abilities else [],
                    'levels': learnsets.get(pointers.get(match[1]), []), 'machines': [], 'from': []}
        for match in re.finditer(r'\[SPECIES_(\w+)\]\s*=\s*TMHM_LEARNSET\((.*?)\),\n', read(DATA / 'tmhm_learnsets.h'), re.S):
            if match[1] in self.species:
                self.species[match[1]]['machines'] = re.findall(r'TMHM\((?:TM|HM)\d+_(\w+)\)', match[2])
        for match in re.finditer(r'\[SPECIES_(\w+)\]\s*=\s*\{(\{.*?\})\}', read(DATA / 'evolution.h'), re.S):
            for kind, value, to in re.findall(r'EVO_(\w+),\s*(\w+),\s*SPECIES_(\w+)', match[2]):
                if to in self.species:
                    self.species[to]['from'].append((match[1], kind, value))

        table = re.search(r'gTypeEffectiveness\[\d*\] =\s*\{(.*?)\n\};', read('src/battle_main.c'), re.S)[1]
        self.effect = defaultdict(lambda: 1.0)
        for attack, defend, result in re.findall(r'TYPE_(\w+),\s*TYPE_(\w+),\s*TYPE_MUL_(\w+)', table):
            if attack != 'FORESIGHT':
                self.effect[attack, defend] = {'NOT_EFFECTIVE': 0.5, 'SUPER_EFFECTIVE': 2.0, 'NO_EFFECT': 0.0}[result]
            else:
                break  # the entries after this one stop counting only under Foresight
        for attack, defend in re.findall(r'TYPE_(NORMAL|FIGHTING),\s*TYPE_(GHOST),\s*TYPE_MUL_NO_EFFECT', table):
            self.effect[attack, defend] = 0.0
        self.types = [name for name in dict.fromkeys(name for key in self.effect for name in key) if name != 'MYSTERY']

        parties = {}
        for match in re.finditer(r'(sParty_\w+)\[\] = \{(.*?)\n\};', read('src/data/trainer_parties.h'), re.S):
            parties[match[1]] = [(int(re.search(r'\.lvl = (\d+)', mon)[1]), re.search(r'SPECIES_(\w+)', mon)[1])
                                 for mon in re.split(r'\n    \},', match[2]) if '.lvl' in mon]
        self.trainers = {match[1]: parties.get(match[2], [])
                         for match in re.finditer(r'\[TRAINER_(\w+)\] = \{.*?\((sParty_\w+)\)', read('src/data/trainers.h'), re.S)}

    def find(self, name):
        name = name.upper()
        if name not in self.species:
            sys.exit(f'No species is called {name}')
        return name

    def damage(self, attack, name):
        """How much a type hurts a species. Only an ability that it always has counts as protection."""
        mon = self.species[name]
        if mon['abilities'] and all(IMMUNE.get(ability) == attack for ability in mon['abilities']):
            return 0
        result = 1
        for kind in mon['types']:
            result *= self.effect[attack, kind]
        return result

    def first_level(self, name, seen=()):
        """The lowest level at which it can exist. Stones and friendship count as any level, trades as never."""
        ways = [(max(self.first_level(before, seen + (name,)), int(value) if kind.startswith('LEVEL') and value.isdigit() else 1)
                 if not kind.startswith('TRADE') else 100)
                for before, kind, value in self.species[name]['from'] if before not in seen]
        return min(ways, default=1)

    def hits(self, moves):
        """The types that these moves hit for double damage or more."""
        attacks = {self.moves[move]['type'] for move in moves if self.moves[move]['power'] >= WEAK_MOVE}
        return {kind for kind in self.types if any(self.effect[attack, kind] > 1 for attack in attacks)}

    def known(self, name, level):
        return [move for at, move in self.species[name]['levels'] if at <= level]


def describe(game, move):
    info = game.moves[move]
    return f'{move} ({info["type"].lower()}, {info["split"]}' + (f', {info["power"]})' if info['power'] else ')')


def trainers(game, args):
    """The trainers of a map, to choose levels that fit around it."""
    shared = SCRIPTS.read_text()
    for name in args.maps:
        folder = Path('data/maps') / name
        if not folder.exists():
            sys.exit(f'{folder} not found')
        scripts = (folder / 'scripts.inc').read_text() + shared
        found = []
        for person in json.loads((folder / 'map.json').read_text()).get('object_events', []):
            script = re.search(rf'^{re.escape(person.get("script", "-"))}::(.*?)^\tend', scripts, re.S | re.M)
            found += re.findall(r'trainerbattle\w* TRAINER_(\w+)', script[1]) if script else []
        parties = {trainer: game.trainers[trainer] for trainer in dict.fromkeys(found) if game.trainers.get(trainer)}
        best = [max(party)[0] for party in parties.values()]
        print(f'{name}: ' + (f'{len(best)} trainers, strongest Pokemon L{min(best)}-{max(best)}' if best else 'no trainers'))
        for trainer, party in parties.items():
            print(f'  {trainer}: ' + ', '.join(f'{species} {level}' for level, species in party))


def learn(game, args):
    name = game.find(args.species)
    mon = game.species[name]
    print(f'{name}: {"/".join(mon["types"])}, {" or ".join(mon["abilities"])}, total {sum(mon["stats"])}')
    print('  ' + ', '.join(f'{stat} {value}' for stat, value in zip(STATS, mon['stats'])))
    if game.first_level(name) > args.level:
        print(f'  Not possible below L{game.first_level(name)}' if game.first_level(name) < 100 else '  Only by trade')
    used = sorted((level, trainer) for trainer, party in game.trainers.items() for level, species in party if species == name)
    print('  Used by: ' + (', '.join(f'{trainer} {level}' for level, trainer in used[:6]) + (' ...' if len(used) > 6 else '') if used else 'no trainer'))
    print(f'  By L{args.level}: ' + ', '.join(f'{at} {describe(game, move)}' for at, move in mon['levels'] if at <= args.level))
    print('  Next: ' + (', '.join(f'{at} {describe(game, move)}' for at, move in mon['levels'] if at > args.level) or 'nothing'))
    print('  Machines: ' + ', '.join(describe(game, move) for move in mon['machines'] if game.moves[move]['power']))


def check(game, args):
    team, coverage, problems = [], set(), []
    for member in args.members:
        parts = member.split(':')
        if len(parts) != 3 or not parts[1].isdigit():
            sys.exit(f'{member}: write SPECIES:LEVEL:MOVE,MOVE,...')
        name, level, moves = game.find(parts[0]), int(parts[1]), parts[2].upper().split(',')
        unknown = [move for move in moves if move not in game.moves]
        if unknown:
            sys.exit(f'No move is called {", ".join(unknown)}')
        if len(moves) > 4:
            problems.append(f'{name} has {len(moves)} moves')
        if game.first_level(name) > level:
            problems.append(f'{name} cannot exist at L{level}')
        for move in moves:
            if move not in game.known(name, level) + game.species[name]['machines']:
                problems.append(f'{name} cannot know {move} at L{level}')
        team.append(name)
        coverage |= game.hits(moves)
        print(f'{name} {level}: ' + ', '.join(describe(game, move) for move in moves))
    print('Hits for double damage: all types' if len(coverage) == len(game.types) else
          'Cannot hit for double damage: ' + ', '.join(kind for kind in game.types if kind not in coverage))
    for kind in game.types:
        weak = [f'{name} x{game.damage(kind, name):g}' for name in team if game.damage(kind, name) > 1]
        safe = [name for name in team if game.damage(kind, name) < 1]
        if weak:
            print(f'  {kind:<9} hurts {", ".join(weak)}; ' + (f'{", ".join(safe)} can take it' if safe else 'NOBODY can take it'))
    for problem in problems:
        print(f'PROBLEM: {problem}')
    sys.exit(bool(problems))


def suggest(game, args):
    """Balanced teams: no weakness without someone who can take it, few shared ones, and wide coverage."""
    fixed, banned = [game.find(name) for name in args.include], {game.find(name) for name in args.exclude}
    used = {species for trainer, party in game.trainers.items() for level, species in party if level < args.unused_below}
    fits = lambda name: (400 <= sum(game.species[name]['stats']) <= 540 and game.first_level(name) <= args.level
                         and name not in banned and name not in used)
    pool = fixed + sorted((name for name in game.species if name not in fixed and fits(name)), key=lambda name: -sum(game.species[name]['stats']))[:60]
    bit = {kind: 1 << i for i, kind in enumerate(game.types)}
    facts = {name: (sum(bit[kind] for kind in game.hits(game.known(name, args.level))),
                    sum(bit[kind] for kind in game.types if game.damage(kind, name) > 1),
                    sum(bit[kind] for kind in game.types if game.damage(kind, name) < 1)) for name in pool}
    found = []
    for rest in itertools.combinations(pool[len(fixed):], args.size - len(fixed)):
        team = (*fixed, *rest)
        hit = weak = twice = safe = 0
        for name in team:
            covers, weakness, resists = facts[name]
            hit, twice, weak, safe = hit | covers, twice | weak & weakness, weak | weakness, safe | resists
        score = 2 * hit.bit_count() - 3 * twice.bit_count() - 4 * (weak & ~safe).bit_count()
        found.append((score, sum(sum(game.species[name]['stats']) for name in team), team, hit, twice, weak & ~safe))
    listed = lambda bits: ', '.join(kind for kind in game.types if bit[kind] & bits) or 'none'
    for _, _, team, hit, twice, exposed in sorted(found, reverse=True)[:args.top]:
        print(f'{", ".join(team)}\n    not hit: {listed(~hit)}; shared weakness: {listed(twice)}; nobody can take: {listed(exposed)}')
    often = Counter(name for entry in sorted(found, reverse=True)[:200] for name in entry[2])
    print('Often in the best 200: ' + ', '.join(name for name, _ in often.most_common(12)))
    print('Counts level-up moves only. Pick the four moves of each and run check.')


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest='command', required=True)
    command = commands.add_parser('trainers', help='teams on a map')
    command.add_argument('maps', nargs='+')
    command.set_defaults(run=trainers)
    command = commands.add_parser('learn', help='types, stats and moves of a species')
    command.add_argument('species')
    command.add_argument('level', type=int)
    command.set_defaults(run=learn)
    command = commands.add_parser('check', help='coverage, weaknesses and impossible moves of a team')
    command.add_argument('members', nargs='+')
    command.set_defaults(run=check)
    command = commands.add_parser('suggest', help='balanced teams at a level')
    command.add_argument('level', type=int)
    command.add_argument('--with', dest='include', nargs='+', default=[], metavar='SPECIES')
    command.add_argument('--not', dest='exclude', nargs='+', default=[], metavar='SPECIES')
    command.add_argument('--size', type=int, default=4)
    command.add_argument('--unused-below', type=int, default=0, metavar='LEVEL', help='leave out species that a trainer uses below this level')
    command.add_argument('--top', type=int, default=10)
    command.set_defaults(run=suggest)
    args = parser.parse_args()
    if not DATA.exists():
        sys.exit('Run this from the root of the repo')
    args.run(Game(), args)


if __name__ == '__main__':
    main()
