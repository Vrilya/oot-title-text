#!/usr/bin/env python3
"""
oot_title_text.py - Edits title-screen NO CONTROLLER and PRESS START text
in decompressed Ocarina of Time ROMs.

Usage:
  python3 oot_title_text.py <rom_file> --nocontroller "TEXT" [--nocontroller-x X]
  python3 oot_title_text.py <rom_file> --pressstart "TEXT" [--pressstart-x X]
  python3 oot_title_text.py <rom_file> --nocontroller "TEXT" --pressstart "TEXT"
  python3 oot_title_text.py <rom_file> --reset-nocontroller
  python3 oot_title_text.py <rom_file> --reset-pressstart
  python3 oot_title_text.py <rom_file> --reset-all

- NO CONTROLLER: 1-14 characters, A-Z only
- PRESS START:   1-12 characters, A-Z only
- Exactly one space is allowed in each text to control the gap position
- X values are optional and can be 0-255
"""

import argparse
import sys


PAL_NO_CONTROLLER = bytes([
    0x00, 0x00, 0x17, 0x18, 0x0C, 0x18, 0x17, 0x1D,
    0x1B, 0x18, 0x15, 0x15, 0x0E, 0x1B,
])
NTSC_NO_CONTROLLER = bytes([
    0x00, 0x00, 0xB8, 0xB9, 0xAD, 0xB9, 0xB8, 0xBE,
    0xBC, 0xB9, 0xB6, 0xB6, 0xAF, 0xBC,
])
PAL_PRESS_START = bytes([
    0x19, 0x1B, 0x0E, 0x1C, 0x1C, 0x1C, 0x1D, 0x0A,
    0x1B, 0x1D, 0x00, 0x00,
])
NTSC_PRESS_START = bytes([
    0xBA, 0xBC, 0xAF, 0xBD, 0xBD, 0xBD, 0xBE, 0xAB,
    0xBC, 0xBE, 0x00, 0x00,
])


ROM_VERSIONS = {
    'pal-1.0': dict(
        display_name='PAL 1.0',
        build_data_signature=bytes.fromhex(
            '7A656C64614073726434340039382D31312D31302031343A33343A3232'
        ),
        nocontroller={
            'OFFSET_POINTER': 0xE6EC13,
            'OFFSET_LOOP_COUNTER_1': 0xE6EC73,
            'OFFSET_LOOP_COUNTER_2': 0xE6ED23,
            'OFFSET_GAP': 0xE6EC2F,
            'OFFSET_STRING_START': 0xE6F106,
            'OFFSET_X_POS': 0xE6C99F,
            'DEFAULT_POINTER': 0xF8,
            'DEFAULT_NUM_CHARS': 12,
            'DEFAULT_GAP': 1,
            'DEFAULT_X': 0x63,
            'DEFAULT_TEXT': 'NO CONTROLLER',
            'FONT_BASE': 0xA,
            'DEFAULT_STRING': PAL_NO_CONTROLLER,
        },
        pressstart={
            'OFFSET_LOOP_COUNTER_1': 0xE6EE63,
            'OFFSET_LOOP_COUNTER_2': 0xE6EF37,
            'OFFSET_GAP': 0xE6EE1F,
            'OFFSET_STRING_START': 0xE6F114,
            'OFFSET_X_POS': 0xE6C94F,
            'DEFAULT_TEXT': 'PRESS START',
            'DEFAULT_GAP': 4,
            'DEFAULT_X': 119,
            'DEFAULT_NUM_CHARS': 10,
            'FONT_BASE': 0xA,
            'DEFAULT_STRING': PAL_PRESS_START,
        },
    ),
    'pal-1.1': dict(
        display_name='PAL 1.1',
        build_data_signature=bytes.fromhex(
            '7A656C64614073726434340039382D31312D31382031373A33363A3439'
        ),
        nocontroller={
            'OFFSET_POINTER': 0xE6EDE3,
            'OFFSET_LOOP_COUNTER_1': 0xE6EE43,
            'OFFSET_LOOP_COUNTER_2': 0xE6EEF3,
            'OFFSET_GAP': 0xE6EDFF,
            'OFFSET_STRING_START': 0xE6F2D6,
            'OFFSET_X_POS': 0xE6CB6F,
            'DEFAULT_POINTER': 0x88,
            'DEFAULT_NUM_CHARS': 12,
            'DEFAULT_GAP': 1,
            'DEFAULT_X': 0x63,
            'DEFAULT_TEXT': 'NO CONTROLLER',
            'FONT_BASE': 0xA,
            'DEFAULT_STRING': PAL_NO_CONTROLLER,
        },
        pressstart={
            'OFFSET_LOOP_COUNTER_1': 0xE6F033,
            'OFFSET_LOOP_COUNTER_2': 0xE6F107,
            'OFFSET_GAP': 0xE6EFEF,
            'OFFSET_STRING_START': 0xE6F2E4,
            'OFFSET_X_POS': 0xE6CB1F,
            'DEFAULT_TEXT': 'PRESS START',
            'DEFAULT_GAP': 4,
            'DEFAULT_X': 119,
            'DEFAULT_NUM_CHARS': 10,
            'FONT_BASE': 0xA,
            'DEFAULT_STRING': PAL_PRESS_START,
        },
    ),
    'ntsc-1.0': dict(
        display_name='NTSC 1.0',
        build_data_signature=bytes.fromhex(
            '7A656C64614073726434340039382D31302D32312030343A35363A3331'
        ),
        nocontroller={
            'OFFSET_POINTER': 0xE6E97B,
            'OFFSET_LOOP_COUNTER_1': 0xE6E9DB,
            'OFFSET_LOOP_COUNTER_2': 0xE6EA8B,
            'OFFSET_GAP': 0xE6E997,
            'OFFSET_STRING_START': 0xE6EE66,
            'OFFSET_X_POS': 0xE6C34F,
            'DEFAULT_POINTER': 0x88,
            'DEFAULT_NUM_CHARS': 12,
            'DEFAULT_GAP': 1,
            'DEFAULT_X': 0x63,
            'DEFAULT_TEXT': 'NO CONTROLLER',
            'FONT_BASE': 0xAB,
            'DEFAULT_STRING': NTSC_NO_CONTROLLER,
        },
        pressstart={
            'OFFSET_LOOP_COUNTER_1': 0xE6EBCB,
            'OFFSET_LOOP_COUNTER_2': 0xE6EC9F,
            'OFFSET_GAP': 0xE6EB87,
            'OFFSET_STRING_START': 0xE6EE74,
            'OFFSET_X_POS': 0xE6C2FF,
            'DEFAULT_TEXT': 'PRESS START',
            'DEFAULT_GAP': 4,
            'DEFAULT_X': 119,
            'DEFAULT_NUM_CHARS': 10,
            'FONT_BASE': 0xAB,
            'DEFAULT_STRING': NTSC_PRESS_START,
        },
    ),
    'ntsc-1.1': dict(
        display_name='NTSC 1.1',
        build_data_signature=bytes.fromhex(
            '7A656C64614073726434340039382D31302D32362031303A35383A3435'
        ),
        nocontroller={
            'OFFSET_POINTER': 0xE6ECBB,
            'OFFSET_LOOP_COUNTER_1': 0xE6ED1B,
            'OFFSET_LOOP_COUNTER_2': 0xE6EDCB,
            'OFFSET_GAP': 0xE6ECD7,
            'OFFSET_STRING_START': 0xE6F1A6,
            'OFFSET_X_POS': 0xE6C68F,
            'DEFAULT_POINTER': 0x28,
            'DEFAULT_NUM_CHARS': 12,
            'DEFAULT_GAP': 1,
            'DEFAULT_X': 0x63,
            'DEFAULT_TEXT': 'NO CONTROLLER',
            'FONT_BASE': 0xAB,
            'DEFAULT_STRING': NTSC_NO_CONTROLLER,
        },
        pressstart={
            'OFFSET_LOOP_COUNTER_1': 0xE6EF0B,
            'OFFSET_LOOP_COUNTER_2': 0xE6EFDF,
            'OFFSET_GAP': 0xE6EEC7,
            'OFFSET_STRING_START': 0xE6F1B4,
            'OFFSET_X_POS': 0xE6C63F,
            'DEFAULT_TEXT': 'PRESS START',
            'DEFAULT_GAP': 4,
            'DEFAULT_X': 119,
            'DEFAULT_NUM_CHARS': 10,
            'FONT_BASE': 0xAB,
            'DEFAULT_STRING': NTSC_PRESS_START,
        },
    ),
    'ntsc-1.2': dict(
        display_name='NTSC 1.2',
        build_data_signature=bytes.fromhex(
            '7A656C64614073726434340039382D31312D31322031383A31373A3033'
        ),
        nocontroller={
            'OFFSET_POINTER': 0xE6EEBB,
            'OFFSET_LOOP_COUNTER_1': 0xE6EF1B,
            'OFFSET_LOOP_COUNTER_2': 0xE6EFCB,
            'OFFSET_GAP': 0xE6EED7,
            'OFFSET_STRING_START': 0xE6F3A6,
            'OFFSET_X_POS': 0xE6C88F,
            'DEFAULT_POINTER': 0x98,
            'DEFAULT_NUM_CHARS': 12,
            'DEFAULT_GAP': 1,
            'DEFAULT_X': 0x63,
            'DEFAULT_TEXT': 'NO CONTROLLER',
            'FONT_BASE': 0xAB,
            'DEFAULT_STRING': NTSC_NO_CONTROLLER,
        },
        pressstart={
            'OFFSET_LOOP_COUNTER_1': 0xE6F10B,
            'OFFSET_LOOP_COUNTER_2': 0xE6F1DF,
            'OFFSET_GAP': 0xE6F0C7,
            'OFFSET_STRING_START': 0xE6F3B4,
            'OFFSET_X_POS': 0xE6C83F,
            'DEFAULT_TEXT': 'PRESS START',
            'DEFAULT_GAP': 4,
            'DEFAULT_X': 119,
            'DEFAULT_NUM_CHARS': 10,
            'FONT_BASE': 0xAB,
            'DEFAULT_STRING': NTSC_PRESS_START,
        },
    ),
    'gc-us': dict(
        display_name='GC US',
        build_data_signature=bytes.fromhex(
            '7A656C6461407372643032326A00000030322D31322D31392031333A32383A3039'
        ),
        nocontroller={
            'OFFSET_POINTER': 0xDFC397,
            'OFFSET_LOOP_COUNTER_1': 0xDFC407,
            'OFFSET_LOOP_COUNTER_2': 0xDFC4BB,
            'OFFSET_GAPS': [0xDFC3E3, 0xDFC497],
            'OFFSET_STRING_START': 0xDFC85E,
            'OFFSET_X_POS': 0xDFA137,
            'DEFAULT_POINTER': 0xC0,
            'DEFAULT_NUM_CHARS': 12,
            'DEFAULT_GAP': 1,
            'DEFAULT_X': 0x63,
            'DEFAULT_TEXT': 'NO CONTROLLER',
            'FONT_BASE': 0xAB,
            'DEFAULT_STRING': NTSC_NO_CONTROLLER,
        },
        pressstart={
            'OFFSET_LOOP_COUNTER_1': 0xDFC5FB,
            'OFFSET_LOOP_COUNTER_2': 0xDFC6D3,
            'OFFSET_GAPS': [0xDFC5D7, 0xDFC6AF],
            'OFFSET_STRING_START': 0xDFC86C,
            'OFFSET_X_POS': 0xDFA0E7,
            'DEFAULT_TEXT': 'PRESS START',
            'DEFAULT_GAP': 4,
            'DEFAULT_X': 119,
            'DEFAULT_NUM_CHARS': 10,
            'FONT_BASE': 0xAB,
            'DEFAULT_STRING': NTSC_PRESS_START,
        },
    ),
    'gc-us-mq': dict(
        display_name='GC US MQ',
        build_data_signature=bytes.fromhex(
            '7A656C6461407372643032326A00000030322D31322D31392031343A30353A3432'
        ),
        nocontroller={
            'OFFSET_POINTER': 0xDFC3FF,
            'OFFSET_LOOP_COUNTER_1': 0xDFC45F,
            'OFFSET_LOOP_COUNTER_2': 0xDFC517,
            'OFFSET_GAPS': [0xDFC413],
            'OFFSET_STRING_START': 0xDFC8CE,
            'OFFSET_X_POS': 0xDFA097,
            'DEFAULT_POINTER': 0x50,
            'DEFAULT_NUM_CHARS': 12,
            'DEFAULT_GAP': 1,
            'DEFAULT_X': 0x63,
            'DEFAULT_TEXT': 'NO CONTROLLER',
            'FONT_BASE': 0xAB,
            'DEFAULT_STRING': NTSC_NO_CONTROLLER,
        },
        pressstart={
            'OFFSET_LOOP_COUNTER_1': 0xDFC657,
            'OFFSET_LOOP_COUNTER_2': 0xDFC733,
            'OFFSET_GAP': 0xDFC59B,
            'OFFSET_STRING_START': 0xDFC8DC,
            'OFFSET_X_POS': 0xDFA047,
            'DEFAULT_TEXT': 'PRESS START',
            'DEFAULT_GAP': 4,
            'DEFAULT_X': 119,
            'DEFAULT_NUM_CHARS': 10,
            'FONT_BASE': 0xAB,
            'DEFAULT_STRING': NTSC_PRESS_START,
        },
    ),
    'gc-eu': dict(
        display_name='GC EU',
        build_data_signature=bytes.fromhex(
            '7A656C6461407372643032326A00000030332D30322D32312032303A31323A3233'
        ),
        nocontroller={
            'OFFSET_POINTER': 0xDFA5EB,
            'OFFSET_LOOP_COUNTER_1': 0xDFA65B,
            'OFFSET_LOOP_COUNTER_2': 0xDFA70F,
            'OFFSET_GAPS': [0xDFA637, 0xDFA6EB],
            'OFFSET_STRING_START': 0xDFAAAE,
            'OFFSET_X_POS': 0xDF8817,
            'DEFAULT_POINTER': 0x20,
            'DEFAULT_NUM_CHARS': 12,
            'DEFAULT_GAP': 1,
            'DEFAULT_X': 0x63,
            'DEFAULT_TEXT': 'NO CONTROLLER',
            'FONT_BASE': 0xA,
            'DEFAULT_STRING': PAL_NO_CONTROLLER,
        },
        pressstart={
            'OFFSET_LOOP_COUNTER_1': 0xDFA84B,
            'OFFSET_LOOP_COUNTER_2': 0xDFA923,
            'OFFSET_GAPS': [0xDFA827, 0xDFA8FF],
            'OFFSET_STRING_START': 0xDFAABC,
            'OFFSET_X_POS': 0xDF87C7,
            'DEFAULT_TEXT': 'PRESS START',
            'DEFAULT_GAP': 4,
            'DEFAULT_X': 119,
            'DEFAULT_NUM_CHARS': 10,
            'FONT_BASE': 0xA,
            'DEFAULT_STRING': PAL_PRESS_START,
        },
    ),
    'gc-eu-mq': dict(
        display_name='GC EU MQ',
        build_data_signature=bytes.fromhex(
            '7A656C6461407372643032326A00000030332D30322D32312032303A33373A3139'
        ),
        nocontroller={
            'OFFSET_POINTER': 0xDFA5CB,
            'OFFSET_LOOP_COUNTER_1': 0xDFA63B,
            'OFFSET_LOOP_COUNTER_2': 0xDFA6EF,
            'OFFSET_GAPS': [0xDFA617, 0xDFA6CB],
            'OFFSET_STRING_START': 0xDFAA8E,
            'OFFSET_X_POS': 0xDF8777,
            'DEFAULT_POINTER': 0x20,
            'DEFAULT_NUM_CHARS': 12,
            'DEFAULT_GAP': 1,
            'DEFAULT_X': 0x63,
            'DEFAULT_TEXT': 'NO CONTROLLER',
            'FONT_BASE': 0xA,
            'DEFAULT_STRING': PAL_NO_CONTROLLER,
        },
        pressstart={
            'OFFSET_LOOP_COUNTER_1': 0xDFA82B,
            'OFFSET_LOOP_COUNTER_2': 0xDFA903,
            'OFFSET_GAPS': [0xDFA807, 0xDFA8DF],
            'OFFSET_STRING_START': 0xDFAA9C,
            'OFFSET_X_POS': 0xDF8727,
            'DEFAULT_TEXT': 'PRESS START',
            'DEFAULT_GAP': 4,
            'DEFAULT_X': 119,
            'DEFAULT_NUM_CHARS': 10,
            'FONT_BASE': 0xA,
            'DEFAULT_STRING': PAL_PRESS_START,
        },
    ),
}
NO_CONTROLLER_MAX_CHARS = 14
PRESS_START_MAX_CHARS = 12


def fail(message):
    print(f"Error: {message}", file=sys.stderr)
    sys.exit(1)


def parse_byte(value, label):
    try:
        byte = int(value, 0)
    except ValueError:
        fail(f"{label} must be a number from 0 to 255, got '{value}'")

    if not 0 <= byte <= 255:
        fail(f"{label} must be from 0 to 255, got {byte}")

    return byte


def char_to_font_index(char, font_base):
    return ord(char) - ord("A") + font_base


def format_bytes(data):
    return " ".join(f"{byte:02X}" for byte in data)


def get_gap_offsets(offsets):
    if "OFFSET_GAPS" in offsets:
        return offsets["OFFSET_GAPS"]
    return [offsets["OFFSET_GAP"]]


def detect_version(rom_data):
    for version, info in ROM_VERSIONS.items():
        if info["build_data_signature"] in rom_data:
            return info["display_name"], info
    return None, None


def validate_text(text, max_chars, default_gap, target_label):
    text = text.strip().upper()
    spaces = text.count(" ")

    if spaces > 1:
        fail(f"{target_label}: only one space allowed, got {spaces}")

    if spaces == 1:
        if text.startswith(" "):
            fail(f"{target_label}: space must be after at least one character")
        gap_pos = len(text[:text.index(" ")]) - 1
        text_clean = text.replace(" ", "")
    else:
        gap_pos = default_gap
        text_clean = text

    if len(text_clean) == 0:
        fail(f"{target_label}: text must contain at least one A-Z character")

    if len(text_clean) > max_chars:
        fail(f"{target_label}: text too long, max {max_chars} characters, got {len(text_clean)}")

    for char in text_clean:
        if not "A" <= char <= "Z":
            fail(f"{target_label}: only A-Z allowed, got '{char}'")

    return text, text_clean, gap_pos


def write_byte(f, offset, value, label):
    f.seek(offset)
    before = f.read(1)
    f.seek(offset)
    f.write(bytes([value]))
    print(f"{label:<15}0x{offset:X}: {before[0]:02X} -> {value:02X}")


def write_bytes(f, offset, data, label):
    f.seek(offset)
    before = f.read(len(data))
    f.seek(offset)
    f.write(data)
    print(f"{label:<15}0x{offset:X}: {format_bytes(before)}")
    print(f"{'':15}-> {format_bytes(data)}")


def write_gaps(f, offsets, gap_pos):
    gap_offsets = get_gap_offsets(offsets)
    for index, offset in enumerate(gap_offsets, 1):
        label = "Gap" if len(gap_offsets) == 1 else f"Gap {index}"
        write_byte(f, offset, gap_pos, label)


def encode_text(text_clean, font_base):
    return bytes(char_to_font_index(char, font_base) for char in text_clean)


def patch_x_only(f, offsets, x_pos, target_label):
    print(f"== {target_label} X ==")
    print(f"X position: {x_pos}")
    write_byte(f, offsets["OFFSET_X_POS"], x_pos, "X position")
    print()


def reset_nocontroller(f, offsets):
    print("== NO CONTROLLER reset ==")
    print(f"Text:       {offsets['DEFAULT_TEXT']}")
    print(f"Gap after:  tecken {offsets['DEFAULT_GAP'] + 1}")
    print(f"X position: {offsets['DEFAULT_X']}")
    print()

    write_byte(f, offsets["OFFSET_POINTER"], offsets["DEFAULT_POINTER"], "Pointer")
    write_byte(f, offsets["OFFSET_LOOP_COUNTER_1"], offsets["DEFAULT_NUM_CHARS"], "Loop counter 1")
    write_byte(f, offsets["OFFSET_LOOP_COUNTER_2"], offsets["DEFAULT_NUM_CHARS"], "Loop counter 2")
    write_gaps(f, offsets, offsets["DEFAULT_GAP"])
    write_byte(f, offsets["OFFSET_X_POS"], offsets["DEFAULT_X"], "X position")
    write_bytes(f, offsets["OFFSET_STRING_START"], offsets["DEFAULT_STRING"], "String")
    print()


def patch_nocontroller(f, text, offsets, x_pos=None):
    text, text_clean, gap_pos = validate_text(
        text, NO_CONTROLLER_MAX_CHARS, offsets["DEFAULT_GAP"], "NO CONTROLLER"
    )
    encoded = encode_text(text_clean, offsets["FONT_BASE"])
    num_chars = len(encoded)
    extra = max(0, num_chars - offsets["DEFAULT_NUM_CHARS"])
    new_pointer_val = offsets["DEFAULT_POINTER"] - extra

    # Keep shorter strings at the vanilla read start. The two prefix padding
    # bytes are consumed only when extending to 13 or 14 characters.
    prefix_padding_len = max(0, NO_CONTROLLER_MAX_CHARS - max(num_chars, offsets["DEFAULT_NUM_CHARS"]))
    suffix_padding_len = NO_CONTROLLER_MAX_CHARS - prefix_padding_len - num_chars
    padded_string = bytes(prefix_padding_len) + encoded + bytes(suffix_padding_len)

    print("== NO CONTROLLER ==")
    print(f"Text:       {text}")
    print(f"Characters: {num_chars}")
    print(f"Gap after:  tecken {gap_pos + 1}")
    if x_pos is not None:
        print(f"X position: {x_pos}")
    print(f"Font base:  0x{offsets['FONT_BASE']:02X}")
    print(f"Encoded:    {format_bytes(encoded)}")
    print()

    write_byte(f, offsets["OFFSET_POINTER"], new_pointer_val, "Pointer")
    write_byte(f, offsets["OFFSET_LOOP_COUNTER_1"], num_chars, "Loop counter 1")
    write_byte(f, offsets["OFFSET_LOOP_COUNTER_2"], num_chars, "Loop counter 2")
    write_gaps(f, offsets, gap_pos)
    if x_pos is not None:
        write_byte(f, offsets["OFFSET_X_POS"], x_pos, "X position")
    write_bytes(f, offsets["OFFSET_STRING_START"], padded_string, "String")
    print()


def reset_pressstart(f, offsets):
    print("== PRESS START reset ==")
    print(f"Text:       {offsets['DEFAULT_TEXT']}")
    print(f"Gap after:  tecken {offsets['DEFAULT_GAP'] + 1}")
    print(f"X position: {offsets['DEFAULT_X']}")
    print()

    write_byte(f, offsets["OFFSET_LOOP_COUNTER_1"], offsets["DEFAULT_NUM_CHARS"], "Loop counter 1")
    write_byte(f, offsets["OFFSET_LOOP_COUNTER_2"], offsets["DEFAULT_NUM_CHARS"], "Loop counter 2")
    write_gaps(f, offsets, offsets["DEFAULT_GAP"])
    write_byte(f, offsets["OFFSET_X_POS"], offsets["DEFAULT_X"], "X position")
    write_bytes(f, offsets["OFFSET_STRING_START"], offsets["DEFAULT_STRING"], "String")
    print()


def patch_pressstart(f, text, offsets, x_pos=None):
    text, text_clean, gap_pos = validate_text(
        text, PRESS_START_MAX_CHARS, offsets["DEFAULT_GAP"], "PRESS START"
    )
    encoded = encode_text(text_clean, offsets["FONT_BASE"])
    num_chars = len(encoded)
    padded_string = encoded + bytes(PRESS_START_MAX_CHARS - num_chars)

    print("== PRESS START ==")
    print(f"Text:       {text}")
    print(f"Characters: {num_chars}")
    print(f"Gap after:  tecken {gap_pos + 1}")
    if x_pos is not None:
        print(f"X position: {x_pos}")
    print(f"Font base:  0x{offsets['FONT_BASE']:02X}")
    print(f"Encoded:    {format_bytes(encoded)}")
    print()

    write_byte(f, offsets["OFFSET_LOOP_COUNTER_1"], num_chars, "Loop counter 1")
    write_byte(f, offsets["OFFSET_LOOP_COUNTER_2"], num_chars, "Loop counter 2")
    write_gaps(f, offsets, gap_pos)
    if x_pos is not None:
        write_byte(f, offsets["OFFSET_X_POS"], x_pos, "X position")
    write_bytes(f, offsets["OFFSET_STRING_START"], padded_string, "String")
    print()


def build_parser():
    parser = argparse.ArgumentParser(
        description="Edit NO CONTROLLER and PRESS START text in decompressed OoT ROMs.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""Examples:
  python3 oot_title_text.py oot.z64 --nocontroller "KONTROLL SAKNAS"
  python3 oot_title_text.py oot.z64 --pressstart "TRYCK START" --pressstart-x 104
  python3 oot_title_text.py oot.z64 --nocontroller "KONTROLL SAKNAS" --nocontroller-x 88 --pressstart "TRYCK START"
  python3 oot_title_text.py oot.z64 --reset-all
""",
    )
    parser.add_argument("rom_file", help="Path to a decompressed OoT ROM")
    parser.add_argument("--nocontroller", "--no-controller", dest="nocontroller_text", metavar="TEXT")
    parser.add_argument("--nocontroller-x", "--no-controller-x", dest="nocontroller_x", metavar="X")
    parser.add_argument("--reset-nocontroller", "--reset-no-controller", action="store_true")
    parser.add_argument("--pressstart", "--press-start", dest="pressstart_text", metavar="TEXT")
    parser.add_argument("--pressstart-x", "--press-start-x", dest="pressstart_x", metavar="X")
    parser.add_argument("--reset-pressstart", "--reset-press-start", action="store_true")
    parser.add_argument("--reset-all", action="store_true")
    return parser


def normalize_args(args, parser):
    if args.reset_all:
        args.reset_nocontroller = True
        args.reset_pressstart = True

    if args.reset_nocontroller and (args.nocontroller_text is not None or args.nocontroller_x is not None):
        parser.error("--reset-nocontroller cannot be combined with --nocontroller or --nocontroller-x")

    if args.reset_pressstart and (args.pressstart_text is not None or args.pressstart_x is not None):
        parser.error("--reset-pressstart cannot be combined with --pressstart or --pressstart-x")

    args.nocontroller_x = (
        None if args.nocontroller_x is None else parse_byte(args.nocontroller_x, "NO CONTROLLER X")
    )
    args.pressstart_x = (
        None if args.pressstart_x is None else parse_byte(args.pressstart_x, "PRESS START X")
    )

    has_operation = any([
        args.nocontroller_text is not None,
        args.nocontroller_x is not None,
        args.reset_nocontroller,
        args.pressstart_text is not None,
        args.pressstart_x is not None,
        args.reset_pressstart,
    ])
    if not has_operation:
        parser.error("nothing to do; pass --nocontroller, --pressstart, an X option, or a reset option")


def main():
    parser = build_parser()
    args = parser.parse_args()
    normalize_args(args, parser)

    try:
        with open(args.rom_file, "rb") as f:
            rom_data = f.read()
    except FileNotFoundError:
        fail(f"ROM file '{args.rom_file}' not found")

    version, info = detect_version(rom_data)
    if version is None:
        fail("unknown or unsupported ROM version")

    print(f"Detected ROM: {version}")
    print()

    with open(args.rom_file, "r+b") as f:
        if args.reset_nocontroller:
            reset_nocontroller(f, info["nocontroller"])
        elif args.nocontroller_text is not None:
            patch_nocontroller(f, args.nocontroller_text, info["nocontroller"], args.nocontroller_x)
        elif args.nocontroller_x is not None:
            patch_x_only(f, info["nocontroller"], args.nocontroller_x, "NO CONTROLLER")

        if args.reset_pressstart:
            reset_pressstart(f, info["pressstart"])
        elif args.pressstart_text is not None:
            patch_pressstart(f, args.pressstart_text, info["pressstart"], args.pressstart_x)
        elif args.pressstart_x is not None:
            patch_x_only(f, info["pressstart"], args.pressstart_x, "PRESS START")

    print("Done!")


if __name__ == "__main__":
    main()
