#!/usr/bin/env python3
"""Make and check the art of the extra player characters (graphics/player_characters). See README.md.

  python3 tools/player_characters/player_characters.py look SPRITE
  python3 tools/player_characters/player_characters.py make NAME [...] [--out DIR]
  python3 tools/player_characters/player_characters.py check [NAME ...] [--holes] [--rom]
  python3 tools/player_characters/player_characters.py sheet [NAME ...] [--against REF] [--out DIR]
  python3 tools/player_characters/player_characters.py save NAME[,COLOR] FILE.sav OUT.sav

Run it from the root of the repo. It needs Pillow.
"""
import argparse
import io
import re
import struct
import subprocess
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    sys.exit('This tool needs Pillow: python3 -m pip install Pillow')

sys.dont_write_bytecode = True
from characters import CHARACTERS

ART = Path('graphics/player_characters')
PEOPLE = Path('graphics/object_events/pics/people')
MAP_PALETTES = Path('graphics/object_events/palettes')
BACKGROUND = (150, 200, 150)

# What the game expects of every file: size of a frame, and the possible numbers of frames
SHEETS = {
    'normal': (16, 32, (9,)),
    'surf_run': (16, 32, (14,)),
    'bike': (32, 32, (9,)),
    'item': (32, 32, (9,)),
    'fish': (32, 32, (12,)),
    'vs_seeker_bike': (32, 32, (6,)),
    'fly': (64, 64, (2,)),
    'map_icon': (16, 16, (1,)),
    'credits': (64, 64, (4, 6)),
    'back': (64, 64, (4,)),
    'front': (64, 64, (1,)),
}
STACKED = ('fly', 'credits', 'back')  # frames one below the other; the rest are side by side
MAP_SHEETS = ('normal', 'surf_run', 'bike', 'item', 'fish', 'vs_seeker_bike', 'fly', 'map_icon')
PALETTE_OF = {**dict.fromkeys(MAP_SHEETS, 'map'), 'back': 'back', 'front': 'front'}  # credits.png has its own

# The surf blob and the Fly bird are drawn with the player's map palette, and use these positions
SHARED_POSITIONS = (6, 7, 9, 10, 15)
BLACK = 15


# Frames: lists of rows of palette positions, 0 is clear

def read_palette(path):
    lines = Path(path).read_text().split('\n')[3:19]
    return [tuple(map(int, line.split())) for line in lines]


def write_palette(path, palette):
    rows = ''.join('%d %d %d\r\n' % tuple(color) for color in palette)
    Path(path).write_bytes(('JASC-PAL\r\n0100\r\n16\r\n' + rows).encode())


def image_palette(image):
    values = image.getpalette()[:48]
    values += [0] * (48 - len(values))
    return [tuple(values[i:i + 3]) for i in range(0, 48, 3)]


def split_frames(image, width, height):
    """The frames of an indexed image, from left to right and top to bottom."""
    pixels = image.load()
    return [[[pixels[left + x, top + y] % 16 for x in range(width)] for y in range(height)]
            for top in range(0, image.height, height) for left in range(0, image.width, width)]


def read_frames(path, width, height=32):
    with Image.open(path) as image:
        return split_frames(image, width, height)


def save_frames(path, frames, palette, stacked=False):
    width, height = len(frames[0][0]), len(frames[0])
    size = (width, height * len(frames)) if stacked else (width * len(frames), height)
    image = Image.new('P', size)
    image.putpalette([value for color in palette for value in color])
    for i, frame in enumerate(frames):
        assert len(frame) == height and all(len(row) == width for row in frame), (path, i)
        for y, row in enumerate(frame):
            for x, value in enumerate(row):
                image.putpixel((x, y + i * height) if stacked else (x + i * width, y), value)
    image.save(path, bits=4)


def blank(width, height):
    return [[0] * width for _ in range(height)]


def copy(frame):
    return [row[:] for row in frame]


def art(text, key=None):
    """A drawing in text: hexadecimal positions, or letters of a key. Dots are clear."""
    return [[0 if c == '.' else key[c] if key else int(c, 16) for c in row] for row in text.strip('\n').split('\n')]


def paste(frame, drawing, left, top):
    for y, row in enumerate(drawing, top):
        for x, value in enumerate(row, left):
            if value and 0 <= y < len(frame) and 0 <= x < len(frame[0]):
                frame[y][x] = value


def widen(frame):
    """A 16 pixel wide frame in the middle of a 32 pixel wide one."""
    return [[0] * 8 + row + [0] * 8 for row in frame]


def find_holes(frame):
    """Clear pixels that the background cannot reach from the edge, as (x, y)."""
    height, width = len(frame), len(frame[0])
    outside = set()
    queue = [(x, y) for y in range(height) for x in range(width) if (x in (0, width - 1) or y in (0, height - 1)) and not frame[y][x]]
    while queue:
        x, y = queue.pop()
        if (x, y) in outside:
            continue
        outside.add((x, y))
        for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= a < width and 0 <= b < height and not frame[b][a]:
                queue.append((a, b))
    return [(x, y) for y in range(height) for x in range(width) if not frame[y][x] and (x, y) not in outside]


def blacken_holes(frame, last_row=26):
    """Holes near the head are gaps in the outline. Lower ones are real, as between the legs."""
    for x, y in find_holes(frame):
        if y <= last_row:
            frame[y][x] = BLACK


def fill_small_holes(frame, most=5):
    """Fills holes of up to `most` pixels with the commonest color around them."""
    left = set(find_holes(frame))
    while left:
        queue, hole = [left.pop()], []
        while queue:
            x, y = queue.pop()
            hole.append((x, y))
            for near in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if near in left:
                    left.discard(near)
                    queue.append(near)
        if len(hole) > most:
            continue
        around = [frame[y + b][x + a] for x, y in hole for a in (-1, 0, 1) for b in (-1, 0, 1) if frame[y + b][x + a]]
        around = [value for value in around if value != BLACK] or around
        color = max(sorted(around), key=around.count)  # the lowest position, if several are as common
        for x, y in hole:
            frame[y][x] = color


def touch_up(settings, sheet, frames):
    """Pixels set by hand, so that they are still there after the next `make`."""
    for i, x, y, value in settings.get('touch_up', {}).get(sheet, ()):
        frames[i][y][x] = value


# make: the map sprites
#
# The walking frames are the NPC's own, recolored. For the poses that NPCs don't have, the NPC's head
# goes on Red's body, and Red's clothes get the NPC's colors.

SKIN = {1: (255, 213, 180), 2: (246, 189, 148), 3: (222, 148, 115), 4: (129, 61, 61)}
SKIN_REFLECTION = {1: (255, 238, 213), 2: (255, 230, 205), 3: (255, 205, 164), 4: (197, 139, 131)}

STANDING = {'D': 0, 'U': 1, 'L': 2}  # frames of normal.png
NECK_COLUMNS = {'D': (4, 11), 'U': (4, 11), 'L': (4, 10)}
CAP = (8, 11, 12)  # colors that tell where Red's head is in a frame

BALL = art('''
.494
644f
9aaf
.fff''')
BALL_AT = {2: (11, 22), 3: (18, 21), 4: (19, 18)}  # item frame: where the hand is

VS_SEEKER_LOW = art('''
699996
697796
fa77af
.faaf.''')
VS_SEEKER_FRONT = art('''
.6666.
699996
697796
6a77a6
fa77af
.faaf.''')
VS_SEEKER_BACK = art('''
.6666.
699996
696696
6a66a6
fa66af
.faaf.''')
VS_SEEKERS = [(VS_SEEKER_LOW, 10, 21), (VS_SEEKER_LOW, 17, 21), (VS_SEEKER_FRONT, 18, 15), (VS_SEEKER_BACK, 18, 15)]

# Where the fishing rod is in each frame of red_fish.png. It keeps its colors.
ROD = [
    lambda x, y: y <= 13 and x >= 22 or 14 <= y <= 15 and x >= 24,
    lambda x, y: y <= 11,
    lambda x, y: y <= 17 and x < 12 or y == 18 and x < 13 or y == 19 and x < 14 or y == 20 and x < 15,
    lambda x, y: y == 21 and x < 8 or y == 22 and x < 12 or 23 <= y <= 24 and x < 15 or y == 25 and x < 17,
    lambda x, y: y >= 18 and x in (20, 21) and (y > 19 or x == 20),
    lambda x, y: y >= 17 and x >= 20,
    lambda x, y: y <= 11 and x >= 21 or 12 <= y <= 13 and x >= 22,
    lambda x, y: y <= 10,
    lambda x, y: y <= 17 and x in (10, 11) and (y < 16 or x == 10),
    lambda x, y: y <= 14 and x <= 10,
    lambda x, y: y >= 20 and x < 12,
    lambda x, y: y >= 20 and x in (15, 16),
]

# Fly: Red's place on the bird, as row: (first column, last column), for each frame of bird.png with him on it
RED_FLYING_OUT = {
    21: (27, 32), 22: (25, 33), 23: (24, 34), 24: (24, 35), 25: (25, 35), 26: (24, 35), 27: (24, 35), 28: (24, 36),
    29: (24, 36), 30: (24, 35), 31: (25, 34), 32: (27, 35), 33: (29, 33), 34: (28, 32), 35: (29, 31)}
RED_FLYING_IN = {
    21: (26, 32), 22: (24, 33), 23: (25, 35), 24: (24, 34), 25: (24, 35), 26: (24, 34), 27: (24, 35), 28: (25, 35),
    29: (25, 35), 30: (26, 36), 31: (27, 35), 32: (27, 33), 33: (27, 34), 34: (27, 34), 35: (27, 33), 36: (26, 32)}


def make_map_palettes(settings):
    """The map palette, and the paler one of the reflection in water."""
    shared = read_palette(MAP_PALETTES / 'player.pal')
    shared_reflection = read_palette(MAP_PALETTES / 'player_reflection.pal')
    palette = [read_palette(MAP_PALETTES / f'{settings["background"]}.pal')[0]] + [None] * 15
    reflection = [(148, 230, 230)] + [None] * 15
    for i in range(1, 16):
        if i in SHARED_POSITIONS:
            palette[i], reflection[i] = shared[i], shared_reflection[i]
        elif i in settings['colors']:
            palette[i] = settings['colors'][i]
            reflection[i] = tuple(min(255, value + 66) for value in palette[i])
        elif i in SKIN:
            palette[i], reflection[i] = SKIN[i], SKIN_REFLECTION[i]
        else:
            sys.exit(f'colors: position {i} is missing')
    return palette, reflection


def recolor_walking(settings):
    """The NPC's own frames, with the positions of the player's palette."""
    positions = settings['positions']
    unknown = {}
    frames = []
    for i, (source, facing) in enumerate(zip(read_frames(PEOPLE / f'{settings["source"]}.png', 16)[:9], 'DULDDUULL')):
        step = 1 if i > 2 else 0  # the body is a pixel lower while walking
        frame = blank(16, 32)
        for y in range(32):
            for x in range(16):
                value = source[y][x]
                if not value:
                    continue
                for area in settings.get('body', ()):
                    first, last = area.get('columns', (0, 15))
                    if y - step >= area['from_row'] and facing in area.get('facing', 'DUL') and first <= x <= last and value in area['positions']:
                        frame[y][x] = area['positions'][value]
                        break
                else:
                    if value in (1, 2, 3, 4, BLACK):  # skin and outline are the same in every palette
                        frame[y][x] = value
                    elif value in positions:
                        frame[y][x] = positions[value]
                    else:
                        unknown.setdefault(value, (i, x, y))
        frames.append(frame)
    if unknown:
        sys.exit('positions: missing ' + ', '.join(f'{value} (frame {i}, x {x}, y {y})' for value, (i, x, y) in sorted(unknown.items())))
    return frames


class Dresser:
    """Turns Red's frames into the character's."""

    def __init__(self, settings, walking):
        self.settings = settings
        self.heads = {facing: walking[i] for facing, i in STANDING.items()}
        red = read_frames(PEOPLE / 'red_normal.png', 16)
        self.red_heads = {facing: red[i] for facing, i in STANDING.items()}
        self.head_pixels = {facing: self.find_head(facing) for facing in STANDING}
        shirt = settings['shirt']
        sleeves, pack = settings.get('sleeves', (shirt[1], shirt[1])), settings.get('pack', shirt)
        self.clothes = {11: shirt[0], 12: shirt[1], 9: shirt[0], 10: shirt[1], 8: settings.get('outline', shirt[1]),
                        5: sleeves[0], 6: sleeves[1], 13: pack[0], 14: pack[1], 1: 3}

    def find_head(self, facing):
        head = self.settings['head']
        frame = self.heads[facing]
        neck = NECK_COLUMNS[facing]
        hair_columns = head.get('hair_columns', {}).get(facing, (0, 15))
        return [(x, y) for y in range(32) for x in range(16) if frame[y][x] and (
            y <= head['last_row']
            or y == head['last_row'] + 1 and neck[0] <= x <= neck[1]
            or y <= head.get('hair_last_row', 0) and frame[y][x] in head.get('hair', ()) and hair_columns[0] <= x <= hair_columns[1])]

    def locate_red(self, frame, facing):
        """How far Red's head is from its place in his standing frame."""
        width, standing = len(frame[0]), self.red_heads[facing]
        cap = [(x, y) for y in range(11, 19) for x in range(16) if standing[y][x] in CAP]
        best = None
        for dx in range(-9 if width == 16 else -4, 10 if width == 16 else 17):
            for dy in range(-10, 9):
                score = sum(0 <= y + dy < 32 and 0 <= x + dx < width and frame[y + dy][x + dx] == standing[y][x] for x, y in cap)
                if best is None or score > best[0]:
                    best = (score, dx, dy)
        return best[1:]

    def recolor(self, value, row):
        if value == 7 or value == 6 and row > 25:  # Red's jeans
            for end, light, dark in self.settings['legs']:
                if row < end:
                    return light if value == 7 else dark
            return light if value == 7 else dark
        return self.clothes.get(value, value)

    def dress(self, frame, facing, keep=lambda x, y: False, bike_from=99):
        """keep(x, y) tells which pixels are an object; from row bike_from on, some colors are the bike's."""
        width = len(frame[0])
        dx, dy = self.locate_red(frame, facing)
        standing = self.red_heads[facing]
        out = blank(width, 32)
        for y in range(32):
            for x in range(width):
                value = frame[y][x]
                if not value:
                    continue
                column, row = x - dx, y - dy  # in Red's standing frame
                if facing == 'L' and value in (1, 8) and column >= 13:
                    continue  # a loose strap of his bag
                if facing == 'U' and value == 4 and row > 22 and 5 <= column <= 10:
                    value = 14  # the edge of his bag
                on_head = 0 <= column < 16 and 0 <= row < 32 and (standing[row][column] or 11 <= row <= 13)
                if keep(x, y):
                    out[y][x] = {5: 6, 11: 12, 13: 9}.get(value, value)
                elif row == 23 and facing == 'L' and column <= 10 and value in (2, 3, 4):
                    continue  # his chin
                elif row > 22:
                    bike = {5: 6, 6: 6, 9: 9, 10: 10} if y >= bike_from else {}
                    out[y][x] = bike.get(value) or self.recolor(value, row)
                elif not on_head and value not in (8, 9, 10, 11, 12):  # an arm beside the head, but not his cap
                    out[y][x] = self.recolor(value, row)
        dy += self.settings['head']['lower_by']
        for x, y in self.head_pixels[facing]:
            a, b = x + dx, y + dy
            if 0 <= b < 32 and 0 <= a < width and not (frame[b][a] and keep(a, b)):
                out[b][a] = self.heads[facing][y][x]
        return out

    def dress_sheet(self, sheet, width, facings, keeps=None, wide=False, **options):
        frames = read_frames(PEOPLE / f'red_{sheet}.png', width)
        if wide:
            frames = [widen(frame) for frame in frames]
        out = []
        for i, (frame, facing) in enumerate(zip(frames, facings)):
            out.append(self.dress(frame, facing, **({'keep': keeps[i]} if keeps else {}), **options))
        return out


def turn_head(standing, rows):
    """The standing frame with the head a pixel to the left, then to the right."""
    left, right = copy(standing), copy(standing)
    for y in range(rows):
        left[y] = standing[y][1:] + [0]
        right[y] = [0] + standing[y][:-1]
    return [left, right]


def ride_bird(bird_frame, red, rider, left, top):
    """Puts the rider where Red is on the Fly bird."""
    bird = read_frames('graphics/field_effects/pics/bird.png', 64, 64)[bird_frame]
    for y, (first, last) in red.items():
        for x in range(first, last + 1):
            bird[y][x] = 0
    for y in range(20, 31):  # what is left of him around those columns
        for x in range(64):
            if bird[y][x] not in (0, 5, 6, BLACK):
                bird[y][x] = 0
    out = copy(bird)
    for y, row in enumerate(rider, top):
        for x, value in enumerate(row, left):
            # The head is in front of the far wing. The body is behind the neck and the near wing.
            if value and (y <= 30 and x < 37 or not bird[y][x] and y in red):
                out[y][x] = value
    for y, (first, last) in red.items():
        if y >= 31:
            for x in range(first, last + 1):
                out[y][x] = out[y][x] or 6
    for y in range(37, 64):
        out[y] = [6 if value == 7 else value for value in out[y]]
    blacken_holes(out, 40)
    return out


def make_map_icon(standing, head_pixels, lower_by):
    icon = blank(16, 16)
    top = min(y for y in range(32) if any(standing[y])) - 2
    pixels = [(x, y - top) for x, y in head_pixels if y <= 22 + (lower_by == 0)]
    for x, y in pixels:
        if 0 <= y < 16:
            icon[y][x] = standing[y + top][x]
    chin = max(y for x, y in pixels) + 1
    if chin < 16:
        for x in range(5, 11):
            icon[chin][x] = icon[chin][x] or BLACK
    return icon


def make_map_sprites(settings, folder):
    palette, reflection = make_map_palettes(settings)
    walking = recolor_walking(settings)
    dresser = Dresser(settings, walking)
    head = settings['head']

    run = dresser.dress_sheet('surf_run', 16, 'DULDDDUUULLL')
    bike = dresser.dress_sheet('bike', 32, 'DULDDUULL', bike_from=26)
    fish = dresser.dress_sheet('fish', 32, 'LLLLUUUUDDDD', keeps=ROD)
    item = dresser.dress_sheet('item', 16, 'D' * 9, wide=True)
    vs_seeker_bike = dresser.dress_sheet('vs_seeker_bike', 32, 'D' * 6, bike_from=26)
    for i, (x, y) in BALL_AT.items():
        paste(item[i], BALL, x, y)
    for i, (drawing, x, y) in enumerate(VS_SEEKERS):
        paste(item[5 + i], drawing, x, y)
        paste(vs_seeker_bike[2 + i], drawing, x, y - 1)
    for frame in run + bike + fish + item + vs_seeker_bike:
        blacken_holes(frame)

    sheets = {
        'normal': walking,
        'surf_run': run + turn_head(walking[0], head['last_row'] + (1 if head['lower_by'] else 0)),
        'bike': bike,
        'item': item,
        'fish': fish,
        'vs_seeker_bike': vs_seeker_bike,
        'fly': [ride_bird(1, RED_FLYING_OUT, widen(walking[0]), 14, 9), ride_bird(2, RED_FLYING_IN, walking[1], 21, 9)],
        'map_icon': [make_map_icon(walking[0], dresser.head_pixels['D'], head['lower_by'])],
    }
    for name, frames in sheets.items():
        touch_up(settings, name, frames)
        save_frames(folder / f'{name}.png', frames, palette, name in STACKED)
    write_palette(folder / 'map.pal', palette)
    write_palette(folder / 'reflection.pal', reflection)


# make: the run in the credits
#
# Red's or Leaf's body with other colors, and a head drawn as text in the settings

CREDITS_COLORS = {0: (57, 57, 123), 8: (115, 115, 131), 9: (238, 238, 255), 10: (189, 189, 213), BLACK: (0, 0, 0)}
HEAD_KEY = {'L': 1, 'M': 5, 'D': 6, 'O': 13,          # hair: light, medium, dark, outline
            's': 2, 't': 3, 'u': 4,                   # skin
            'A': 11, 'B': 12,                         # the colors that the player chooses
            'w': 9, 'g': 10, 'k': BLACK, 'H': 14, 'h': 7}


def run_like_red(frame, settings):
    """Returns the body and the place that the head's position counts from."""
    top = next(y for y in range(64) if 4 in frame[y])
    left = frame[top].index(4) - 19
    shirt, legs, pack, cap = settings['shirt'], settings['legs'], settings['pack'], settings.get('red_head')
    head_rows = 14 if cap else 13
    out = copy(frame)
    for y in range(64):
        for x in range(64):
            value, column, row = frame[y][x], x - left, y - top
            if not value:
                continue
            if row < head_rows:
                if column >= 31:
                    pass  # his fist
                elif not cap:
                    out[y][x] = 0
                elif value == 4 and column > 22:  # the outline of the back of the cap, then his hair
                    out[y][x] = cap['cap'][2] if row < 9 else cap['hair']
                else:
                    out[y][x] = {11: cap['cap'][0], 12: cap['cap'][1], 1: 3}.get(value, value)
            elif row == 13 and 17 <= column < 30:
                out[y][x] = 0
            else:
                if settings.get('shorts') and (row > 38 or row > 30 and column >= 36):
                    jeans = {7: 2, 5: 3, 6: 4}
                elif row > 26:
                    jeans = {7: legs[0], 5: legs[1], 6: legs[2]}
                else:
                    jeans = {7: shirt[0], 5: shirt[0], 6: shirt[2]}
                out[y][x] = {1: pack[1], 13: pack[0], 14: pack[1], 11: shirt[0], 12: shirt[1], **jeans}.get(value, value)
    return out, left, top


def run_like_leaf(frame, settings):
    top = next(y for y in range(64) if 8 in frame[y])
    left = frame[top].index(8) - 22
    shirt, skirt, socks = settings['shirt'], settings['skirt'], settings['socks']
    out = copy(frame)
    for y in range(64):
        for x in range(64):
            value, column, row = frame[y][x], x - left, y - top
            if not value:
                continue
            # Her head and hair
            if row <= 14 or row <= 20 and column >= 30 and value in (1, 4, BLACK) or row in (15, 16) and (column <= 25 and value == BLACK or column >= 27):
                out[y][x] = 0
            elif (row >= 40 or row >= 28 and column >= 36) and value in (5, 6, 7):
                out[y][x] = socks[value - 5]
            elif row >= 20 and value in (13, 14) or value == 1:  # her bag
                out[y][x] = {13: 10, 14: 8, 1: 8}[value]
            elif value in (5, 6, 7):
                out[y][x] = {7: shirt[0], 5: shirt[1], 6: shirt[2]}[value]
            elif value in (11, 12):
                out[y][x] = skirt[value - 11]
    return out, left, top


def make_credits(character, folder):
    settings = character['credits']
    body, sheet = {'red': (run_like_red, 'player_male'), 'leaf': (run_like_leaf, 'player_female')}[settings['body']]
    frames = []
    for frame in read_frames(f'graphics/credits/{sheet}.png', 64, 64)[:6]:
        out, left, top = body(frame, settings)
        if 'head' in settings:
            paste(out, art(settings['head'], HEAD_KEY), left + settings['head_at'][0], top + settings['head_at'][1])
        fill_small_holes(out)
        frames.append(out)
    touch_up(character, 'credits', frames)
    colors = {**CREDITS_COLORS, **settings['colors']}
    save_frames(folder / 'credits.png', frames, [colors[i] for i in range(16)], stacked=True)


def look(args):
    """Prints a map sprite standing down, up and left as positions of its palette, to write settings from."""
    path = PEOPLE / f'{args.sprite}.png'
    if not path.exists():
        sys.exit(f'{path} not found')
    frames = read_frames(path, 16)[:3]
    print('row  ' + '  '.join(f'{facing:<16}' for facing in ('D (down)', 'U (up)', 'L (left)')))
    for y in range(32):
        if any(any(frame[y]) for frame in frames):
            print(f'{y:3}  ' + '  '.join(''.join('%x' % value if value else '.' for value in frame[y]) for frame in frames))
    with Image.open(path) as image:
        for i, color in enumerate(image_palette(image)):
            print(f'{i:2} {i:x}  {color}')


def make(args):
    for name in args.names:
        if name not in CHARACTERS:
            sys.exit(f'{name} has no settings in {Path(__file__).parent / "characters.py"}. It has: {", ".join(CHARACTERS)}')
    for name in args.names:
        folder = args.out / name
        folder.mkdir(parents=True, exist_ok=True)
        before = {path.name: path.read_bytes() for path in folder.iterdir() if path.suffix in ('.png', '.pal')}
        make_map_sprites(CHARACTERS[name], folder)
        if 'credits' in CHARACTERS[name]:
            make_credits(CHARACTERS[name], folder)
        changed = [path.name for path in sorted(folder.iterdir()) if path.suffix in ('.png', '.pal') and path.read_bytes() != before.get(path.name)]
        print(f'{folder}: ' + (f'wrote {", ".join(changed)}' if changed else 'no changes'))


# check

def check_character(name, show_holes):
    """Returns the problems, and the holes as notes."""
    folder = ART / name
    problems, notes = [], []
    palettes = {}
    for pal in ('map', 'reflection', 'front', 'back'):
        if (folder / f'{pal}.pal').exists():
            palettes[pal] = read_palette(folder / f'{pal}.pal')
        else:
            problems.append(f'{pal}.pal is missing')
    for pal, source in (('map', 'player'), ('reflection', 'player_reflection')):
        shared = read_palette(MAP_PALETTES / f'{source}.pal')
        for i in SHARED_POSITIONS:
            if pal in palettes and palettes[pal][i] != shared[i]:
                problems.append(f'{pal}.pal: position {i} is {palettes[pal][i]}, but the surf blob and the Fly bird need {shared[i]}')

    for sheet, (width, height, counts) in SHEETS.items():
        path = folder / f'{sheet}.png'
        if not path.exists():
            problems.append(f'{path.name} is missing')
            continue
        with Image.open(path) as image:
            sizes = [(width, height * n) if sheet in STACKED else (width * n, height) for n in counts]
            if image.size not in sizes:
                problems.append(f'{path.name} is {image.width}x{image.height}, not ' + ' or '.join(f'{w}x{h}' for w, h in sizes))
                continue
            if image.mode != 'P':
                problems.append(f'{path.name} is not an indexed image')
                continue
            if image.getextrema()[1] > 15:
                problems.append(f'{path.name} uses more than 16 colors')
                continue
            pal = PALETTE_OF.get(sheet)
            if pal in palettes and image_palette(image) != palettes[pal]:
                problems.append(f'{path.name} and {pal}.pal have different colors')
            frames = split_frames(image, width, height)
        used = {value for frame in frames for row in frame for value in row}
        clothes = (12, 13) if sheet == 'front' else (11, 12)
        if sheet != 'map_icon' and not used & set(clothes):
            problems.append(f'{path.name} has nothing in positions {clothes[0]} and {clothes[1]}, so the color choice changes nothing')
        for i, frame in enumerate(frames):
            if not any(map(any, frame)):
                problems.append(f'{path.name}: frame {i} is empty')
            holes = find_holes(frame) if show_holes else []
            if holes:
                notes.append(f'{path.name}: frame {i} has {len(holes)} clear pixels inside, the first at {holes[0][0]},{holes[0][1]}')
    return problems, notes


def extra_characters():
    """Names in the order of the game's tables: PLAYER_CHARACTER_* from the first extra one on."""
    text = Path('include/player_character.h').read_text()
    names = re.findall(r'^\s+PLAYER_CHARACTER_(\w+),?$', text, re.M)
    first = re.search(r'define FIRST_EXTRA_PLAYER_CHARACTER PLAYER_CHARACTER_(\w+)', text)[1]
    return [name.lower() for name in names[names.index(first):] if name != 'COUNT']


def check_rom(names):
    """Compares every map frame and the map palettes in pokefirered.gba with the images."""
    rom_path, map_path = Path('pokefirered.gba'), Path('pokefirered.map')
    if not rom_path.exists() or not map_path.exists():
        sys.exit('--rom needs pokefirered.gba and pokefirered.map: run make first')
    rom, symbols = rom_path.read_bytes(), map_path.read_text()

    def find(symbol):
        return int(re.search(rf'^\s+0x0*([0-9a-f]+)\s+{symbol}$', symbols, re.M)[1], 16)

    def read(fmt, address):
        return struct.unpack_from('<' + fmt, rom, address - 0x08000000)

    def rom_frame(address, width, height):
        frame = blank(width, height)
        for i in range(width * height):
            tile, pixel = divmod(i, 64)
            byte = rom[address - 0x08000000 + i // 2]
            frame[tile // (width // 8) * 8 + pixel // 8][tile % (width // 8) * 8 + pixel % 8] = byte >> 4 if i & 1 else byte & 15
        return frame

    problems, count = [], 0
    order = extra_characters()
    for name in names:
        if name not in order:
            problems.append(f'{name} is not in include/player_character.h')
            continue
        folder, index = ART / name, order.index(name)
        sheet = {s: read_frames(folder / f'{s}.png', SHEETS[s][0]) for s in ('normal', 'surf_run', 'bike', 'item', 'fish', 'vs_seeker_bike')}
        sit, run = sheet['surf_run'][:3], sheet['surf_run'][3:]
        # In the order of PLAYER_CHARACTER_GRAPHICS (src/data/object_events/player_characters.h)
        states = [('walking and running', sheet['normal'] + run), ('bike', sheet['bike']),
                  ('surfing', [sit[i] for i in (0, 1, 2, 0, 0, 1, 1, 2, 2, 0, 1, 2)]), ('field move', sheet['item']),
                  ('fishing', sheet['fish']), ('VS Seeker', sheet['item']), ('VS Seeker on the bike', sheet['vs_seeker_bike'])]
        for i, (state, frames) in enumerate(states):
            info, = read('I', find('gPlayerCharacterGraphicsInfo') + (index * len(states) + i) * 4)
            width, height = read('hh', info + 8)  # struct ObjectEventGraphicsInfo
            images, = read('I', info + 28)
            for j, frame in enumerate(frames):
                address, = read('I', images + j * 8)  # struct SpriteFrameImage
                count += 1
                if rom_frame(address, width, height) != frame:
                    problems.append(f'{name}: {state} frame {j} in the ROM differs from its image')
        for pal, table in (('map', 'gPlayerCharacterMapPalettes'), ('reflection', 'gPlayerCharacterReflectionPalettes')):
            address, = read('I', find(table) + index * 4)
            colors = tuple(r // 8 | g // 8 << 5 | b // 8 << 10 for r, g, b in read_palette(folder / f'{pal}.pal'))
            if read('16H', address) != colors:
                problems.append(f'{name}: the palette in the ROM differs from {pal}.pal')
    print(f'ROM: compared {count} map frames')
    return problems


def check(args):
    good = []
    for name in args.names:
        problems, notes = check_character(name, args.holes)
        print(f'{name}: ' + (f'{len(problems)} problems' if problems else 'ok'))
        for line in problems + notes:
            print('  ' + line)
        if not problems:
            good.append(name)
    rom_problems = check_rom(good) if args.rom else []  # the others may lack files
    for line in rom_problems:
        print('  ' + line)
    sys.exit(len(good) < len(args.names) or bool(rom_problems))


# sheet

MARGIN, GAP, LABEL = 24, 8, 28
PAPER, INK = (236, 241, 234), (30, 42, 34)


def color_choices():
    """The clothes of each PLAYER_COLOR_* in src/player_color.c."""
    text = Path('src/player_color.c').read_text()
    rgb = r'RGB\((\d+), (\d+), (\d+)\)'
    out = {}
    for match in re.finditer(rf'\[PLAYER_COLOR_(\w+)\] = {{\s+\.clothes = {{{rgb}, {rgb}}}', text):
        values = [int(value) * 255 // 31 for value in match.groups()[1:]]
        out[match[1].capitalize()] = (tuple(values[:3]), tuple(values[3:]))
    return out


def draw_frame(frame, palette, scale, clothes=None, first=11):
    palette = list(palette)
    if clothes:
        palette[first:first + 2] = clothes
    image = Image.new('RGB', (len(frame[0]), len(frame)), BACKGROUND)
    for y, row in enumerate(frame):
        for x, value in enumerate(row):
            if value:
                image.putpixel((x, y), palette[value])
    return image.resize((image.width * scale, image.height * scale), Image.NEAREST)


def load_sheet(data, sheet):
    with Image.open(data) as image:
        return split_frames(image, *SHEETS[sheet][:2]), image_palette(image)


def stack(rows):
    """Puts (label, images) rows on one page."""
    width = max(sum(image.width + GAP for image in images) for _, images in rows)
    height = sum(LABEL + max(image.height for image in images) + GAP for _, images in rows)
    page = Image.new('RGB', (width + 2 * MARGIN, height + 2 * MARGIN), PAPER)
    draw = ImageDraw.Draw(page)
    y = MARGIN
    for label, images in rows:
        draw.text((MARGIN, y), label, font=ImageFont.load_default(16), fill=INK)
        y += LABEL
        x = MARGIN
        for image in images:
            page.paste(image, (x, y))
            x += image.width + GAP
        y += max(image.height for image in images) + GAP
    return page


def review_page(name):
    """Every frame of a character, and the color choices."""
    folder = ART / name
    sheets = {sheet: load_sheet(folder / f'{sheet}.png', sheet) for sheet in SHEETS if (folder / f'{sheet}.png').exists()}
    rows = []
    if 'back' in sheets:
        frames, palette = sheets['back']
        rows.append((f'{name}: back.png', [draw_frame(frame, palette, 5) for frame in frames]))
    for label, clothes in {'as drawn': None, **color_choices()}.items():
        images = []
        for sheet, picks in (('front', (0,)), ('back', (0, 3)), ('credits', (0,)), ('normal', (0, 1, 2)), ('bike', (2,)), ('map_icon', (0,))):
            if sheet in sheets:
                frames, palette = sheets[sheet]
                images += [draw_frame(frames[i], palette, 2, clothes, 12 if sheet == 'front' else 11) for i in picks]
        if images:
            rows.append((f'Color: {label}', images))
    for sheet, (frames, palette) in sheets.items():
        if sheet != 'back':
            rows.append((f'{sheet}.png', [draw_frame(frame, palette, 2 if sheet in ('credits', 'fly') else 3) for frame in frames]))
    return stack(rows) if rows else None


def comparison_page(name, ref):
    """The images that differ from a commit, before above after. New images have no before."""
    rows = []
    for sheet in SHEETS:
        path = ART / name / f'{sheet}.png'
        old = subprocess.run(['git', 'show', f'{ref}:{path.as_posix()}'], capture_output=True).stdout
        if not path.exists():
            continue
        before, after = load_sheet(io.BytesIO(old), sheet) if old else None, load_sheet(path, sheet)
        if before != after:
            scale = 4 if sheet in ('back', 'front') else 3 if sheet not in STACKED else 2
            if before:
                rows.append((f'{name}: {path.name} at {ref}', [draw_frame(frame, before[1], scale) for frame in before[0]]))
            rows.append((f'{name}: {path.name} now', [draw_frame(frame, after[1], scale) for frame in after[0]]))
    return stack(rows) if rows else None


def sheet(args):
    if args.against and subprocess.run(['git', 'rev-parse', '-q', '--verify', f'{args.against}^{{commit}}'], capture_output=True).returncode:
        sys.exit(f'{args.against} is not a commit')
    args.out.mkdir(parents=True, exist_ok=True)
    for name in args.names:
        page = comparison_page(name, args.against) if args.against else review_page(name)
        if page is None:
            print(f'{name}: ' + ('no images differ' if args.against else 'no images'))
            continue
        path = args.out / (f'{name}-changes.png' if args.against else f'{name}.png')
        page.save(path)
        print(path)


# save

SECTOR_SIZE = 0x1000
SECTOR_SIGNATURE = 0x08012025
SAVE_BLOCK_2_SIZE = 0xF24
PLAYER_GENDER, PLAYER_COLOR, PLAYER_CHARACTER = 0x08, 0x90, 0x91  # in struct SaveBlock2 (include/global.h)


def checksum(data):
    total = sum(struct.unpack(f'<{len(data) // 4}I', data)) & 0xFFFFFFFF
    return ((total >> 16) + total) & 0xFFFF


def save(args):
    """Changes the character and color in a copy of a save, to see them in any part of the game."""
    name, _, color = args.character.partition(',')
    header, table = Path('include/player_character.h').read_text(), Path('src/player_character.c').read_text()
    order = [found.lower() for found in re.findall(r'^\s+PLAYER_CHARACTER_(\w+),?$', header, re.M) if found != 'COUNT']
    if name not in order:
        sys.exit(f'{name} is not in include/player_character.h. It has: {", ".join(order)}')
    entry = re.search(rf'\[PLAYER_CHARACTER_{name.upper()}\] = {{(.*?)\n    }},', table, re.S)[1]
    colors = [found.lower() for found in color_choices()]
    color = color or re.search(r'\.originalColor = PLAYER_COLOR_(\w+)', entry)[1].lower()
    if color not in colors:
        sys.exit(f'{color} is not a color: {", ".join(colors)}')
    if args.out.resolve() == args.file.resolve():
        sys.exit('write to another file, to keep the original')

    data, changed = bytearray(args.file.read_bytes()), 0
    for start in range(0, len(data) - SECTOR_SIZE + 1, SECTOR_SIZE):
        sector, old, signature = struct.unpack_from('<HHI', data, start + 0xFF4)
        block = data[start:start + SAVE_BLOCK_2_SIZE]
        if sector != 0 or signature != SECTOR_SIGNATURE or checksum(block) != old:
            continue
        block[PLAYER_GENDER] = '.gender = FEMALE' in entry
        block[PLAYER_COLOR] = colors.index(color)
        block[PLAYER_CHARACTER] = order.index(name)
        data[start:start + SAVE_BLOCK_2_SIZE] = block
        struct.pack_into('<H', data, start + 0xFF6, checksum(block))
        changed += 1
    if not changed:
        sys.exit(f'{args.file} has no save that this build can read')
    args.out.write_bytes(data)
    print(f'{args.out}: {name}, {color}')


def main():
    parser = argparse.ArgumentParser(description='Make and check the art of the extra player characters. See tools/player_characters/README.md.')
    commands = parser.add_subparsers(dest='command', required=True)
    command = commands.add_parser('look', help='print a map sprite as palette positions, to write settings from')
    command.add_argument('sprite', metavar='SPRITE', help=f'a file in {PEOPLE}, without .png')
    command.set_defaults(run=look)
    command = commands.add_parser('make', help='make the map sprites and the credits run from the settings in characters.py')
    command.add_argument('names', nargs='+', metavar='NAME')
    command.add_argument('--out', type=Path, default=ART, help=f'folder for the NAME folders (default: {ART})')
    command.set_defaults(run=make)
    command = commands.add_parser('check', help='look for mistakes in the images and palettes')
    command.add_argument('names', nargs='*', metavar='NAME', help='default: every character')
    command.add_argument('--holes', action='store_true', help='also list clear pixels inside the sprites; some are real gaps')
    command.add_argument('--rom', action='store_true', help='also compare the map sprites with the built ROM')
    command.set_defaults(run=check)
    command = commands.add_parser('sheet', help='draw pages with every frame and color choice, to review')
    command.add_argument('names', nargs='*', metavar='NAME', help='default: every character')
    command.add_argument('--against', metavar='REF', help='draw only the images that differ from this commit, before and after')
    command.add_argument('--out', type=Path, default=Path('playtests/player_characters'), help='folder for the pages (default: playtests/player_characters)')
    command.set_defaults(run=sheet)
    command = commands.add_parser('save', help='put a character into a copy of a .sav, to see it in any part of the game')
    command.add_argument('character', metavar='NAME[,COLOR]', help='default color: the original one')
    command.add_argument('file', type=Path, metavar='FILE.sav')
    command.add_argument('out', type=Path, metavar='OUT.sav')
    command.set_defaults(run=save)
    args = parser.parse_args()

    if not ART.is_dir():
        sys.exit(f'{ART} not found: run this from the root of the repo')
    everyone = sorted(path.name for path in ART.iterdir() if path.is_dir())
    if args.command in ('check', 'sheet'):
        for name in args.names:
            if name not in everyone:
                sys.exit(f'{ART / name} not found. There are: {", ".join(everyone)}')
        args.names = args.names or everyone
    args.run(args)


if __name__ == '__main__':
    main()
