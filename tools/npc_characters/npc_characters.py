#!/usr/bin/env python3
"""Compare, add and check the art of NPCs and trainers. See README.md.

  python3 tools/npc_characters/npc_characters.py gallery map|portrait [NAME|FILE.png ...] [--scale N] [--grid] [--out FILE]
  python3 tools/npc_characters/npc_characters.py look map|portrait NAME [--frames 0,1,2] [--box LEFT,TOP,RIGHT,BOTTOM]
  python3 tools/npc_characters/npc_characters.py add NAME [--map] [--portrait] [--text male|female] [--own-palette]
  python3 tools/npc_characters/npc_characters.py check NAME ... [--rom]
  python3 tools/npc_characters/npc_characters.py frames NAME SCREENSHOT.png ...

Run it from the root of the repo. It needs Pillow, and shares code with tools/player_characters.
"""
import argparse
import re
import struct
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'player_characters'))
from player_characters import (MAP_PALETTES, PAPER, INK, PEOPLE, Image, ImageDraw, ImageFont, art, blank, draw_frame,
                               image_palette, paste, read_frames, read_palette, save_frames, split_frames, write_palette)

PORTRAITS = Path('graphics/trainers/front_pics')
PORTRAIT_PALETTES = Path('graphics/trainers/palettes')
OBJECTS = Path('src/data/object_events')
SHARED_PALETTES = {'blue': 1, 'pink': 2, 'green': 3, 'white': 4}  # npc_*.pal: PALSLOT_NPC_*
MAP_FRAMES = 9
LAST_GFX_ID = 239  # 240-255 are OBJ_EVENT_GFX_VARS


# Drawing: use these from a scratch script (see the npc-characters skill)

def portrait(name):
    """The frame (rows of palette positions, 0 is clear) and palette of a trainer's portrait."""
    path = PORTRAITS / f'{name}_front_pic.png'
    with Image.open(path) as image:
        return split_frames(image, 64, 64)[0], image_palette(image)


def take(onto, name, box, positions, left=0, top=0):
    """Copies part of an official portrait. box is (left, top, right, bottom); left and top move it.
    positions translates its palette positions to the new palette's; None leaves a position out."""
    frame, _ = portrait(name)
    unknown = set()
    for y in range(box[1], box[3]):
        for x in range(box[0], box[2]):
            value = frame[y][x]
            if not value:
                continue
            if value not in positions:
                unknown.add(value)
            elif positions[value] is not None and 0 <= y + top < 64 and 0 <= x + left < 64:
                onto[y + top][x + left] = positions[value]
    if unknown:
        raise ValueError(f'{name}: no new position for {sorted(unknown)} in {box}')


def save_portrait(name, frame, palette, folder=None):
    """Writes the PNG and the .pal, which must have the same colors in the same order."""
    save_frames((folder or PORTRAITS) / f'{name}_front_pic.png', [frame], palette)
    write_palette((folder or PORTRAIT_PALETTES) / f'{name}.pal', palette)


def save_map_sprite(name, frames, palette, folder=PEOPLE):
    """palette is one of the shared ones (blue, pink, green, white), or 16 colors of its own."""
    colors = read_palette(MAP_PALETTES / f'npc_{palette}.pal') if isinstance(palette, str) else palette
    assert len(frames) == MAP_FRAMES, f'{len(frames)} frames, not {MAP_FRAMES}'
    save_frames(folder / f'{name}.png', frames, colors)


# gallery and look

def load(kind, name):
    """Frames and palette of a map sprite or portrait, by name or by file."""
    path = Path(name) if name.endswith('.png') else PEOPLE / f'{name}.png' if kind == 'map' else PORTRAITS / f'{name}_front_pic.png'
    if not path.exists():
        sys.exit(f'{path} not found')
    with Image.open(path) as image:
        if image.mode != 'P':
            sys.exit(f'{path} is not an indexed image')
        width, height = (16, 32) if kind == 'map' else (64, 64)
        return split_frames(image.crop((0, 0, image.width // width * width, image.height // height * height)), width, height), image_palette(image)


def draw_grid(image, scale, step=8):
    """Lines and numbers every 8 pixels, to find coordinates."""
    draw = ImageDraw.Draw(image)
    for i in range(0, max(image.size) // scale, step):
        draw.line((i * scale, 0, i * scale, image.height), fill=(120, 165, 120))
        draw.line((0, i * scale, image.width, i * scale), fill=(120, 165, 120))
        draw.text((i * scale + 2, 0), str(i), fill=(200, 0, 0))
        draw.text((0, i * scale + 1), str(i), fill=(200, 0, 0))


def is_npc_sheet(path):
    if path.stem.startswith(('red_', 'green_')):  # the player's
        return False
    with Image.open(path) as image:
        return image.mode == 'P' and image.height == 32 and 16 * MAP_FRAMES <= image.width < 32 * MAP_FRAMES


def gallery(args):
    names = args.names
    if not names and args.kind == 'map':
        names = [path.stem for path in sorted(PEOPLE.glob('*.png')) if is_npc_sheet(path)]
    elif not names:
        names = [path.name[:-len('_front_pic.png')] for path in sorted(PORTRAITS.glob('*_front_pic.png'))]
    scale = args.scale or (2 if not args.names else 4)
    tiles = []
    for name in names:
        frames, palette = load(args.kind, name)
        frames = frames[:MAP_FRAMES if args.names else 3] if args.kind == 'map' else frames[:1]
        images = [draw_frame(frame, palette, scale) for frame in frames]
        if args.grid:
            for image in images:
                draw_grid(image, scale)
        tile = Image.new('RGB', (sum(image.width for image in images), images[0].height), PAPER)
        for i, image in enumerate(images):
            tile.paste(image, (i * image.width, 0))
        label = Path(name).stem.removesuffix('_front_pic')
        tiles.append((f'{label}: {shared_palette(palette) or "own"}' if args.kind == 'map' else label, tile))
    width, height = max(tiles[0][1].width, 130) + 8, tiles[0][1].height + 24
    columns = max(1, min(len(tiles), 1600 // width))
    page = Image.new('RGB', (columns * width + 8, -(-len(tiles) // columns) * height + 8), PAPER)
    draw = ImageDraw.Draw(page)
    for i, (label, tile) in enumerate(tiles):
        x, y = i % columns * width + 8, i // columns * height + 4
        draw.text((x, y), label, font=ImageFont.load_default(12), fill=INK)
        page.paste(tile, (x, y + 18))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    page.save(args.out)
    print(args.out)


def look(args):
    """Prints pixels as palette positions, to copy into a drawing in text."""
    frames, palette = load(args.kind, args.name)
    left, top, right, bottom = args.box or (0, 0, len(frames[0][0]), len(frames[0]))
    picks = args.frames or ([0, 1, 2] if args.kind == 'map' else [0])
    print(' '.join('%x=%02x%02x%02x' % (i, *color) for i, color in enumerate(palette)))
    columns = ''.join(str(x % 10) for x in range(left, right))
    print('row  ' + '  '.join(f'{columns}' for _ in picks))
    for y in range(top, bottom):
        rows = [frames[i][y][left:right] for i in picks]
        if any(map(any, rows)):
            print(f'{y:3}  ' + '  '.join(''.join('%x' % value if value else '.' for value in row) for row in rows))


# add

class Sources:
    """Source files that change together: nothing is written unless every change worked."""

    def __init__(self):
        self.texts = {}

    def read(self, path):
        path = Path(path)
        if path not in self.texts:
            self.texts[path] = path.read_text()
        return self.texts[path]

    def insert(self, path, pattern, text, before=False):
        """Inserts text after (or before) the last match of a pattern."""
        matches = list(re.finditer(pattern, self.read(path), re.M | re.S))
        if not matches:
            sys.exit(f'{path}: nothing matches {pattern!r}. Has the file changed? Nothing was written')
        at = matches[-1].start() if before else matches[-1].end()
        self.texts[Path(path)] = self.texts[Path(path)][:at] + text + self.texts[Path(path)][at:]

    def replace(self, path, pattern, text):
        new, count = re.subn(pattern, lambda _: text, self.read(path), flags=re.M)
        if count != 1:
            sys.exit(f'{path}: {count} matches of {pattern!r}, not 1. Nothing was written')
        self.texts[Path(path)] = new

    def write(self):
        for path, text in self.texts.items():
            if text != path.read_text():
                path.write_text(text)
                print(f'changed {path}')


def camel(name):
    return ''.join(part.capitalize() for part in name.split('_'))


def ids(text, prefix):
    return {match[1]: int(match[2]) for match in re.finditer(rf'^#define {prefix}(\w+)\s+(\d+)\b', text, re.M)}


def add_map_sprite(sources, name, palette, text_color):
    upper, title = name.upper(), camel(name)
    constants = 'include/constants/event_objects.h'
    gfx = {key: value for key, value in ids(sources.read(constants), 'OBJ_EVENT_GFX_').items() if value <= LAST_GFX_ID and key != 'VARS'}
    number = max(gfx.values()) + 1
    if number > LAST_GFX_ID:
        sys.exit('No free OBJ_EVENT_GFX_* below 240')
    last = max(gfx, key=gfx.get)
    pointers = OBJECTS / 'object_event_graphics_info_pointers.h'
    match = re.search(rf'\[OBJ_EVENT_GFX_{last}\]\s*= &gObjectEventGraphicsInfo_(\w+),', sources.read(pointers))
    if not match:
        sys.exit(f'{pointers} has no entry for {last}, the last character')
    before = match[1]

    sources.insert(constants, rf'^#define OBJ_EVENT_GFX_{last}\s[^\n]*\n', f'#define OBJ_EVENT_GFX_{upper} {number}\n')
    sources.replace(constants, r'^#define NUM_OBJ_EVENT_GFX\s+\d+', f'#define NUM_OBJ_EVENT_GFX     {number + 1}')

    rules = re.findall(r'^\$\(OBJEVENTGFXDIR\)/people/(\w+)\.4bpp:', sources.read('spritesheet_rules.mk'), re.M)
    rule = f'$(OBJEVENTGFXDIR)/people/{name}.4bpp: %.4bpp: %.png\n\t$(GFX) $< $@ -mwidth 2 -mheight 4\n\n'
    later = next((other for other in rules if other > name), None)
    if later:
        sources.insert('spritesheet_rules.mk', rf'^\$\(OBJEVENTGFXDIR\)/people/{later}\.4bpp:', rule, before=True)
    else:
        sources.insert('spritesheet_rules.mk', rf'^\$\(OBJEVENTGFXDIR\)/people/{rules[-1]}\.4bpp:[^\n]*\n[^\n]*\n\n?', rule)

    own = palette not in SHARED_PALETTES
    graphics = ''
    if own:
        graphics = (f'const u16 gObjectEventPal_{title}[] = INCBIN_U16("graphics/object_events/palettes/{name}.gbapal");\n'
                    f'const u16 gObjectEventPal_{title}Reflection[] = INCBIN_U16("graphics/object_events/palettes/{name}_reflection.gbapal");\n')
    graphics += f'const u16 gObjectEventPic_{title}[] = INCBIN_U16("graphics/object_events/pics/people/{name}.4bpp");\n'
    sources.insert(OBJECTS / 'object_event_graphics.h', rf'^const u16 gObjectEventPic_{before}\[\][^\n]*\n', graphics)

    frames = ''.join(f'    overworld_frame(gObjectEventPic_{title}, 2, 4, {i}),\n' for i in range(MAP_FRAMES))
    sources.insert(OBJECTS / 'object_event_pic_tables.h', rf'^static const struct SpriteFrameImage sPicTable_{before}\[\] = \{{.*?\n\}};\n\n',
                   f'static const struct SpriteFrameImage sPicTable_{title}[] = {{\n{frames}}};\n\n')

    tag, slot = (upper, 'PALSLOT_NPC_SPECIAL') if own else (f'NPC_{palette.upper()}', f'PALSLOT_NPC_{SHARED_PALETTES[palette]}')
    sources.insert(OBJECTS / 'object_event_graphics_info.h',
                   rf'^const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_{before} = \{{.*?\n\}};\n\n?', f'''const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_{title} = {{
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_{tag},
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 256,
    .width = 16,
    .height = 32,
    .paletteSlot = {slot},
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .disableReflectionPaletteLoad = FALSE,
    .tracks = TRACKS_FOOT,
    .oam = &gObjectEventBaseOam_16x32,
    .subspriteTables = gObjectEventSpriteOamTables_16x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_{title},
    .affineAnims = gDummySpriteAffineAnimTable,
}};

''')
    sources.insert(pointers, rf'^const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_{before};\n',
                   f'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_{title};\n')
    sources.insert(pointers, rf'^    \[OBJ_EVENT_GFX_{last}\][^\n]*\n',
                   f'    {f"[OBJ_EVENT_GFX_{upper}]":<40} = &gObjectEventGraphicsInfo_{title},\n')

    # Each row has the text colors of two IDs, an even one and the next
    table, color = 'src/dynamic_placeholder_text_util.c', f'NPC_TEXT_COLOR_{text_color.upper()}'
    if number % 2:
        sources.replace(table, rf'(?<=\[OBJ_EVENT_GFX_{last} / 2\])(?P<gap>\s*)= COLORS\((?P<even>\w+), \w+\),[^\n]*',
                        re.search(rf'\[OBJ_EVENT_GFX_{last} / 2\](\s*= COLORS\(\w+), \w+\)', sources.read(table))[1] + f', {color}), // OBJ_EVENT_GFX_{upper}')
    else:
        sources.insert(table, r'^    \[OBJ_EVENT_GFX_\w+ / 2\][^\n]*\n',
                       f'    {f"[OBJ_EVENT_GFX_{upper} / 2]":<43} = COLORS({color}, NPC_TEXT_COLOR_NEUTRAL), // unused ID\n')

    if own:
        movement = 'src/event_object_movement.c'
        tags = [int(value, 16) for value in re.findall(r'^#define OBJ_EVENT_PAL_TAG_\w+\s+(0x11[0-9A-F]{2})$', sources.read(movement), re.M)]
        free = max(value for value in tags if value != 0x11FF) + 1
        sources.insert(movement, r'^#define OBJ_EVENT_PAL_TAG_NONE\s', ''.join(
            f'#define {f"OBJ_EVENT_PAL_TAG_{upper}{suffix}":<45} 0x{free + i:04X}\n' for i, suffix in enumerate(('', '_REFLECTION'))), before=True)
        sources.insert(movement, r'^    \{gObjectEventPal_\w+,\s+OBJ_EVENT_PAL_TAG_\w+\},\n', ''.join(
            f'    {{{f"gObjectEventPal_{title}{part},":<40} OBJ_EVENT_PAL_TAG_{upper}{suffix}}},\n' for part, suffix in (('', ''), ('Reflection', '_REFLECTION'))))
        sources.insert(movement, r'^static const struct PairedPalettes gSpecialObjectReflectionPaletteSets\[\]',
                       f'static const u16 s{title}ReflectionPaletteTags[] = {{\n' + f'    OBJ_EVENT_PAL_TAG_{upper}_REFLECTION,\n' * 4 + '};\n\n', before=True)
        sources.insert(movement, r'^static const struct PairedPalettes gSpecialObjectReflectionPaletteSets\[\] = \{\n.*?(?=^    \{OBJ_EVENT_PAL_TAG_NONE, NULL\})',
                       f'    {{{f"OBJ_EVENT_PAL_TAG_{upper},":<38} s{title}ReflectionPaletteTags}},\n')
    print(f'OBJ_EVENT_GFX_{upper} is {number}, with ' + ('its own palette' if own else f'the shared {palette} palette'))


def add_portrait(sources, name):
    upper, title = name.upper(), camel(name)
    constants = 'include/constants/trainers.h'
    pics = ids(sources.read(constants), 'TRAINER_PIC_')
    last, number = max(pics, key=pics.get), max(pics.values()) + 1
    sources.insert(constants, rf'^#define TRAINER_PIC_{last}\s[^\n]*\n', f'{f"#define TRAINER_PIC_{upper}":<41} {number}\n')
    for kind in ('gTrainerFrontPic_', 'gTrainerPalette_'):
        sources.insert('include/graphics.h', rf'^extern const u32 {kind}\w+\[\];\n', f'extern const u32 {kind}{title}[];\n')
    sources.insert('src/data/graphics/trainers.h', r'^const u8 gTrainerBackPic_Red\[\]',
                   f'const u32 gTrainerFrontPic_{title}[] = INCBIN_U32("graphics/trainers/front_pics/{name}_front_pic.4bpp.lz");\n'
                   f'const u32 gTrainerPalette_{title}[] = INCBIN_U32("graphics/trainers/palettes/{name}.gbapal.lz");\n\n', before=True)
    tables, anims = 'src/data/trainer_graphics/front_pic_tables.h', 'src/data/trainer_graphics/front_pic_anims.h'
    # This table has no names: one line per portrait
    sources.insert(tables, r'^const struct MonCoords gTrainerFrontPicCoords\[\] =\n\{\n.*?(?=^\};)', '    {.size = 8, .y_offset = 1},\n')
    sources.insert(tables, r'^    TRAINER_SPRITE\(\w[^\n]*\n', f'    TRAINER_SPRITE({upper}, gTrainerFrontPic_{title}, 0x800),\n')
    sources.insert(tables, r'^    TRAINER_PAL\(\w[^\n]*\n', f'    TRAINER_PAL({upper}, gTrainerPalette_{title}),\n')
    sources.insert(anims, r'^const union AnimCmd \*const \*const gTrainerFrontAnimsPtrTable\[\]',
                   f'static const union AnimCmd *const sAnims_{title}[] =\n{{\n    sAnim_GeneralFrame0,\n}};\n\n', before=True)
    sources.insert(anims, r'^    \[TRAINER_PIC_\w+\][^\n]*\n', f'    {f"[TRAINER_PIC_{upper}]":<35} = sAnims_{title},\n')
    print(f'TRAINER_PIC_{upper} is {number}')


def registered(name):
    """Which of its two images the game already has."""
    found = {'map': 'include/constants/event_objects.h', 'portrait': 'include/constants/trainers.h'}
    prefix = {'map': 'OBJ_EVENT_GFX_', 'portrait': 'TRAINER_PIC_'}
    return {kind: name.upper() in ids(Path(path).read_text(), prefix[kind]) for kind, path in found.items()}


def shared_palette(palette):
    """The name of the shared palette with these colors, or None."""
    return next((key for key in SHARED_PALETTES if read_palette(MAP_PALETTES / f'npc_{key}.pal')[1:] == palette[1:]), None)


def add(args):
    if not re.fullmatch(r'[a-z][a-z0-9_]*', args.name):
        sys.exit('Give the name in lower case with underscores, as in the file names')
    if not args.map and not args.portrait:
        sys.exit('Say what to add: --map, --portrait or both')
    have = registered(args.name)
    for kind in ('map', 'portrait'):
        if getattr(args, kind) and have[kind]:
            sys.exit(f'The game already has a {kind} image called {args.name}')
    problems = (check_map_art(args.name, args.own_palette) if args.map else []) + (check_portrait_art(args.name) if args.portrait else [])
    if problems:
        sys.exit('Fix the art first:\n  ' + '\n  '.join(problems))
    sources = Sources()
    if args.map:
        if not args.text:
            sys.exit('--map needs --text male or --text female: the color of the dialogue')
        _, palette = load('map', args.name)
        shared = shared_palette(palette)
        if not shared:
            write_palette(MAP_PALETTES / f'{args.name}.pal', palette)
            # The other characters' reflections are paler versions of their colors
            write_palette(MAP_PALETTES / f'{args.name}_reflection.pal', [(98, 172, 238)] + [tuple(82 + value * 173 // 255 for value in color) for color in palette[1:]])
        add_map_sprite(sources, args.name, shared or 'own', args.text)
    if args.portrait:
        add_portrait(sources, args.name)
    sources.write()


# check

def check_map_art(name, own_palette=False):
    path = PEOPLE / f'{name}.png'
    if not path.exists():
        return [f'{path} is missing']
    with Image.open(path) as image:
        if image.mode != 'P':
            return [f'{path.name} is not an indexed image, so the build would fail']
        if image.size != (16 * MAP_FRAMES, 32):
            return [f'{path.name} is {image.width}x{image.height}, not {16 * MAP_FRAMES}x32']
        if image.getextrema()[1] > 15:
            return [f'{path.name} uses more than 16 colors']
        palette = image_palette(image)
        frames = split_frames(image, 16, 32)
    problems = [f'{path.name}: frame {i} is empty' for i, frame in enumerate(frames) if not any(map(any, frame))]
    if not shared_palette(palette) and not own_palette:
        problems.append(f'{path.name} has other colors, or another order, than all four shared palettes. For its own palette, use --own-palette')
    if shared_palette(palette) and own_palette:
        problems.append(f'{path.name} uses the shared {shared_palette(palette)} palette, so --own-palette would only waste the one free slot')
    # The game shows walking frames a pixel lower, and the art follows it
    tops = [next((y for y, row in enumerate(frame) if any(row)), 0) for frame in frames]
    for standing, walking in ((0, (3, 4)), (1, (5, 6)), (2, (7, 8))):
        for i in walking:
            if tops[i] != tops[standing] + 1:
                problems.append(f'{path.name}: frame {i} starts at row {tops[i]}; walking frames start one row below the standing one ({tops[standing] + 1})')
    return problems


def check_portrait_art(name):
    path, pal = PORTRAITS / f'{name}_front_pic.png', PORTRAIT_PALETTES / f'{name}.pal'
    missing = [f'{file} is missing' for file in (path, pal) if not file.exists()]
    if missing:
        return missing
    with Image.open(path) as image:
        if image.mode != 'P':
            return [f'{path.name} is not an indexed image, so the build would fail']
        if image.size != (64, 64):
            return [f'{path.name} is {image.width}x{image.height}, not 64x64']
        if image.getextrema()[1] > 15:
            return [f'{path.name} uses more than 16 colors']
        palette, frame = image_palette(image), split_frames(image, 64, 64)[0]
    used = {value for row in frame for value in row}
    wrong = [i for i in sorted(used - {0}) if palette[i] != read_palette(pal)[i]]
    problems = [f'{path.name} and {pal.name} have different colors at positions {wrong}'] if wrong else []
    if 0 not in used:
        problems.append(f'{path.name} has no clear pixels: position 0 must be the background')
    return problems


def check_entries(name, have):
    """Every place that must know the character. A missing table entry builds, and fails in the game."""
    upper, title = name.upper(), camel(name)
    places = []
    if have['map']:
        places += [('spritesheet_rules.mk', rf'/people/{name}\.4bpp:'), (OBJECTS / 'object_event_graphics.h', rf'gObjectEventPic_{title}\[\]'),
                   (OBJECTS / 'object_event_pic_tables.h', rf'sPicTable_{title}\[\]'), (OBJECTS / 'object_event_graphics_info.h', rf'gObjectEventGraphicsInfo_{title} ='),
                   (OBJECTS / 'object_event_graphics_info_pointers.h', rf'\[OBJ_EVENT_GFX_{upper}\]'),
                   ('src/dynamic_placeholder_text_util.c', rf'OBJ_EVENT_GFX_{upper}\b')]
    if have['portrait']:
        places += [('include/graphics.h', rf'gTrainerFrontPic_{title}\[\]'), ('src/data/graphics/trainers.h', rf'gTrainerFrontPic_{title}\[\]'),
                   ('src/data/trainer_graphics/front_pic_tables.h', rf'TRAINER_SPRITE\({upper},'), ('src/data/trainer_graphics/front_pic_tables.h', rf'TRAINER_PAL\({upper},'),
                   ('src/data/trainer_graphics/front_pic_anims.h', rf'\[TRAINER_PIC_{upper}\]')]
    problems = [f'{path} has no {pattern}' for path, pattern in places if not re.search(pattern, Path(path).read_text())]
    if have['map']:
        numbers = {key: value for key, value in ids(Path('include/constants/event_objects.h').read_text(), 'OBJ_EVENT_GFX_').items() if value <= LAST_GFX_ID}
        total = int(re.search(r'^#define NUM_OBJ_EVENT_GFX\s+(\d+)', Path('include/constants/event_objects.h').read_text(), re.M)[1])
        if total != max(numbers.values()) + 1:
            problems.append(f'NUM_OBJ_EVENT_GFX is {total}, not {max(numbers.values()) + 1}')
    if have['portrait']:
        pics = max(ids(Path('include/constants/trainers.h').read_text(), 'TRAINER_PIC_').values()) + 1
        table = re.search(r'gTrainerFrontPicCoords\[\] =\n\{\n(.*?)^\};', Path('src/data/trainer_graphics/front_pic_tables.h').read_text(), re.M | re.S)[1]
        if table.count('.size') != pics:
            problems.append(f'gTrainerFrontPicCoords has {table.count(".size")} lines for {pics} portraits')
    return problems


class Rom:
    def __init__(self):
        rom, symbols = Path('pokefirered.gba'), Path('pokefirered.map')
        if not rom.exists() or not symbols.exists():
            sys.exit('--rom needs pokefirered.gba and pokefirered.map: run make first')
        self.data, self.symbols = rom.read_bytes(), symbols.read_text()

    def find(self, symbol):
        match = re.search(rf'^\s+0x0*([0-9a-f]+)\s+{symbol}$', self.symbols, re.M)
        if not match:
            sys.exit(f'{symbol} is not in pokefirered.map: run make')
        return int(match[1], 16)

    def read(self, fmt, address):
        return struct.unpack_from('<' + fmt, self.data, address - 0x08000000)

    def unpack(self, address):
        """LZ77, as the GBA BIOS unpacks it."""
        at = address - 0x08000000
        size, out = int.from_bytes(self.data[at + 1:at + 4], 'little'), bytearray()
        at += 4
        while len(out) < size:
            flags = self.data[at]
            at += 1
            for bit in range(7, -1, -1):
                if len(out) >= size:
                    break
                if flags >> bit & 1:
                    pair = self.data[at] << 8 | self.data[at + 1]
                    at += 2
                    for _ in range((pair >> 12) + 3):
                        out.append(out[-(pair & 0xFFF) - 1])
                else:
                    out.append(self.data[at])
                    at += 1
        return bytes(out[:size])


def tiles_to_frame(data, width, height):
    frame = blank(width, height)
    for i in range(width * height):
        tile, pixel = divmod(i, 64)
        byte = data[i // 2]
        frame[tile // (width // 8) * 8 + pixel // 8][tile % (width // 8) * 8 + pixel % 8] = byte >> 4 if i & 1 else byte & 15
    return frame


def gba_colors(palette):
    return [r // 8 | g // 8 << 5 | b // 8 << 10 for r, g, b in palette]


def check_rom(rom, name, have):
    problems, title = [], camel(name)
    if have['map']:
        frames, palette = load('map', name)
        number = ids(Path('include/constants/event_objects.h').read_text(), 'OBJ_EVENT_GFX_')[name.upper()]
        info = rom.find(f'gObjectEventGraphicsInfo_{title}')
        if rom.read('I', rom.find('gObjectEventGraphicsInfoPointers') + number * 4)[0] != info:
            problems.append(f'gObjectEventGraphicsInfoPointers[{number}] is another character')
        images, = rom.read('I', info + 28)  # struct ObjectEventGraphicsInfo
        for i, frame in enumerate(frames):
            address, = rom.read('I', images + i * 8)  # struct SpriteFrameImage
            if tiles_to_frame(rom.data[address - 0x08000000:], 16, 32) != frame:
                problems.append(f'map frame {i} in the ROM differs from {name}.png')
        if not shared_palette(palette) and list(rom.read('16H', rom.find(f'gObjectEventPal_{title}'))[1:]) != gba_colors(palette)[1:]:
            problems.append('the map palette in the ROM differs from the PNG')
    if have['portrait']:
        frame, palette = portrait(name)
        number = ids(Path('include/constants/trainers.h').read_text(), 'TRAINER_PIC_')[name.upper()]
        pic, = rom.read('I', rom.find('gTrainerFrontPicTable') + number * 8)  # struct CompressedSpriteSheet
        pal, = rom.read('I', rom.find('gTrainerFrontPicPaletteTable') + number * 8)  # struct CompressedSpritePalette
        if tiles_to_frame(rom.unpack(pic), 64, 64) != frame:
            problems.append(f'portrait {number} in the ROM differs from {name}_front_pic.png')
        used = {value for row in frame for value in row} - {0}
        colors = struct.unpack('<16H', rom.unpack(pal))
        if any(colors[i] != gba_colors(palette)[i] for i in used):
            problems.append('the portrait palette in the ROM differs from the PNG')
        if rom.read('B', rom.find('gTrainerFrontPicCoords') + number * 4)[0] != 8:  # struct MonCoords, padded to 4 bytes
            problems.append(f'gTrainerFrontPicCoords has no entry {number}')
    return problems


def check(args):
    rom, bad = Rom() if args.rom else None, 0
    for name in args.names:
        have = registered(name)
        art_there = {'map': (PEOPLE / f'{name}.png').exists(), 'portrait': (PORTRAITS / f'{name}_front_pic.png').exists()}
        kinds = [kind for kind in ('map', 'portrait') if have[kind] or art_there[kind]]
        problems = [] if kinds else ['no map sprite or portrait has this name']
        if 'map' in kinds:
            problems += check_map_art(name, (MAP_PALETTES / f'{name}.pal').exists())
        if 'portrait' in kinds:
            problems += check_portrait_art(name)
        problems += [f'{kind}: the art is there, but the game does not know it yet (add)' for kind in kinds if not have[kind]]
        problems += check_entries(name, have)
        if rom and not problems:
            problems += check_rom(rom, name, have)
        print(f'{name} ({", ".join(kinds)}): ' + (f'{len(problems)} problems' if problems else 'ok'))
        for line in problems:
            print('  ' + line)
        bad += bool(problems)
    sys.exit(bool(bad))


# frames

def frames_command(args):
    """Which frames of a map sprite can be seen, pixel for pixel, in screenshots of the game."""
    frames, palette = load('map', args.name)
    wanted = {}
    for i, frame in enumerate(frames[:MAP_FRAMES]):
        for mirrored in ((False, True) if i in (2, 7, 8) else (False,)):  # the game mirrors only these, for walking right
            rows = [row[::-1] for row in frame] if mirrored else frame
            points = [(x, y, bytes(value >> 3 for value in palette[rows[y][x]])) for y in range(32) for x in range(16) if rows[y][x]]
            # Search for the longest line of pixels first; it is rarely found by chance
            runs = []
            for y in range(32):
                x = 0
                while x < 16:
                    end = x
                    while end < 16 and rows[y][end]:
                        end += 1
                    runs.append((end - x, x, y))
                    x = max(end, x + 1)
            length, left, top = max(runs)
            wanted[i, mirrored] = (points, left, top, b''.join(bytes(value >> 3 for value in palette[rows[top][x]]) for x in range(left, left + length)))
    seen = dict.fromkeys(wanted, 0)
    for path in args.screenshots:
        with Image.open(path) as image:
            data = bytes(value >> 3 for value in image.convert('RGB').resize((240, 160), Image.NEAREST).tobytes())
        for key, (points, left, top, line) in wanted.items():
            at = data.find(line)
            while at >= 0:
                x, y = at // 3 % 240 - left, at // 3 // 240 - top
                if at % 3 == 0 and all(0 <= x + a < 240 and 0 <= y + b < 160 and data[3 * ((y + b) * 240 + x + a):][:3] == color for a, b, color in points):
                    seen[key] += 1
                    break
                at = data.find(line, at + 1)
    names = ['standing down', 'standing up', 'standing left', 'walking down', 'walking down', 'walking up', 'walking up', 'walking left', 'walking left']
    for (i, mirrored), count in seen.items():
        print(f'{i} {names[i].replace("left", "right") if mirrored else names[i]:<15} ' + (f'seen {count} times' if count else 'NOT SEEN'))
    print(f'{sum(map(bool, seen.values()))} of {len(seen)} frames seen in {len(args.screenshots)} screenshots')
    sys.exit(not all(seen.values()))


def numbers(text):
    return tuple(int(value) for value in text.split(','))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest='command', required=True)
    command = commands.add_parser('gallery', help='draw map sprites or portraits side by side')
    command.add_argument('kind', choices=('map', 'portrait'))
    command.add_argument('names', nargs='*', help='names, or files of drafts; all if left out')
    command.add_argument('--scale', type=int)
    command.add_argument('--grid', action='store_true', help='lines and numbers every 8 pixels')
    command.add_argument('--out', type=Path, default=Path('playtests/npc_characters/gallery.png'))
    command.set_defaults(run=gallery)
    command = commands.add_parser('look', help='print pixels as palette positions')
    command.add_argument('kind', choices=('map', 'portrait'))
    command.add_argument('name')
    command.add_argument('--frames', type=numbers)
    command.add_argument('--box', type=numbers)
    command.set_defaults(run=look)
    command = commands.add_parser('add', help='add finished art to the game code')
    command.add_argument('name')
    command.add_argument('--map', action='store_true')
    command.add_argument('--portrait', action='store_true')
    command.add_argument('--text', choices=('male', 'female'), help='dialogue in blue or red')
    command.add_argument('--own-palette', action='store_true', help='the map sprite has colors of its own')
    command.set_defaults(run=add)
    command = commands.add_parser('check', help='look for mistakes in the art and the code')
    command.add_argument('names', nargs='+')
    command.add_argument('--rom', action='store_true', help='also compare the art with the built ROM')
    command.set_defaults(run=check)
    command = commands.add_parser('frames', help='find the frames of a map sprite in screenshots')
    command.add_argument('name')
    command.add_argument('screenshots', nargs='+', type=Path)
    command.set_defaults(run=frames_command)
    args = parser.parse_args()
    if not PEOPLE.exists():
        sys.exit('Run this from the root of the repo')
    args.run(args)


if __name__ == '__main__':
    main()
