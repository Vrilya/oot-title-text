# oot_title_text

oot_title_text is a Python script for editing the title-screen `NO CONTROLLER` and `PRESS START` text in decompressed Ocarina of Time ROMs.

The script supports NTSC 1.0, NTSC 1.1, NTSC 1.2, PAL 1.0, PAL 1.1, GC-EU, GC-EU-MQ, GC-US, and GC-US-MQ. It can edit either title-screen message on its own, or both in a single command. It can also update the horizontal position byte for either message.

The script was written as part of a reverse engineering study of the title screen text layout, the font-index encoding used by the ROM, and the small per-message control values that determine string length, spacing, pointer position, and horizontal placement.

## Background

The title-screen strings are not stored as ASCII text. Each visible character is a font tile index. The script converts `A-Z` into the correct byte values for the detected ROM profile.

There are two font-index bases:

| ROM family | `A` byte | Example |
|------------|----------|---------|
| NTSC / GC-US | `0xAB` | `PRESS START` begins as `BA BC AF ...` |
| PAL / GC-EU | `0x0A` | `PRESS START` begins as `19 1B 0E ...` |

The original strings are:

| Message | NTSC / GC-US bytes | PAL / GC-EU bytes |
|---------|--------------------|-------------------|
| `NO CONTROLLER` | `00 00 B8 B9 AD B9 B8 BE BC B9 B6 B6 AF BC` | `00 00 17 18 0C 18 17 1D 1B 18 15 15 0E 1B` |
| `PRESS START` | `BA BC AF BD BD BD BE AB BC BE 00 00` | `19 1B 0E 1C 1C 1C 1D 0A 1B 1D 00 00` |

The leading `00 00` bytes before `NO CONTROLLER` are normally unused padding. The script uses those two bytes only when expanding `NO CONTROLLER` from 12 visible characters to 13 or 14 visible characters.

## Patch method

Each supported ROM profile supplies the offsets for:

| Field | Purpose |
|-------|---------|
| Build-data signature | Selects the correct ROM profile |
| String bytes | Stores the encoded title-screen text |
| Loop counters | Controls how many characters are drawn |
| Gap byte | Controls where the visual word gap appears |
| X position byte | Controls horizontal text placement |
| `NO CONTROLLER` pointer byte | Moves the read start when using 13 or 14 characters |

The script patches the ROM in place. No segment relocation, table expansion, or checksum update is required for these edits.

## Text rules

Both messages accept uppercase English letters. Lowercase input is converted to uppercase automatically.

| Message | Maximum visible characters | Default text | Default gap byte | Default X |
|---------|----------------------------|--------------|------------------|-----------|
| `NO CONTROLLER` | 14 | `NO CONTROLLER` | `1` | `99` |
| `PRESS START` | 12 | `PRESS START` | `4` | `119` |

A single space may be included in the input text to control the gap position. The space itself is not encoded as a font character. Instead, the script writes the zero-based gap byte used by the title-screen draw code.

For example:

    "PRESS START"

contains a gap after `PRESS`, so the stored gap byte is `4`.

For `NO CONTROLLER`, the original string is 12 visible characters. The script handles longer text this way:

| Visible characters | Pointer behavior | String storage |
|--------------------|------------------|----------------|
| 1-12 | Original pointer is kept | Original two-byte prefix padding remains |
| 13 | Pointer moves back by 1 byte | One prefix padding byte is used |
| 14 | Pointer moves back by 2 bytes | Both prefix padding bytes are used |

`PRESS START` does not need pointer adjustment. It has a fixed 12-byte string area and supports up to 12 visible characters.

## Supported ROM profiles

The script identifies ROM versions by scanning for build-data signatures.

| Profile | Build date/time | Font base |
|---------|-----------------|-----------|
| `ntsc-1.0` | `98-10-21 04:56:31` | `0xAB` |
| `ntsc-1.1` | `98-10-26 10:58:45` | `0xAB` |
| `ntsc-1.2` | `98-11-12 18:17:03` | `0xAB` |
| `pal-1.0` | `98-11-10 14:34:22` | `0x0A` |
| `pal-1.1` | `98-11-18 17:36:49` | `0x0A` |
| `gc-us` | `02-12-19 13:28:09` | `0xAB` |
| `gc-us-mq` | `02-12-19 14:05:42` | `0xAB` |
| `gc-eu` | `03-02-21 20:12:23` | `0x0A` |
| `gc-eu-mq` | `03-02-21 20:37:19` | `0x0A` |

## NO CONTROLLER offsets

| Profile | Pointer | Loop 1 | Loop 2 | Gap | String | X |
|---------|---------|--------|--------|-----|--------|---|
| `ntsc-1.0` | `0xE6E97B` | `0xE6E9DB` | `0xE6EA8B` | `0xE6E997` | `0xE6EE66` | `0xE6C34F` |
| `ntsc-1.1` | `0xE6ECBB` | `0xE6ED1B` | `0xE6EDCB` | `0xE6ECD7` | `0xE6F1A6` | `0xE6C68F` |
| `ntsc-1.2` | `0xE6EEBB` | `0xE6EF1B` | `0xE6EFCB` | `0xE6EED7` | `0xE6F3A6` | `0xE6C88F` |
| `pal-1.0` | `0xE6EC13` | `0xE6EC73` | `0xE6ED23` | `0xE6EC2F` | `0xE6F106` | `0xE6C99F` |
| `pal-1.1` | `0xE6EDE3` | `0xE6EE43` | `0xE6EEF3` | `0xE6EDFF` | `0xE6F2D6` | `0xE6CB6F` |
| `gc-us` | `0xDFC397` | `0xDFC407` | `0xDFC4BB` | `0xDFC3E3`, `0xDFC497` | `0xDFC85E` | `0xDFA137` |
| `gc-us-mq` | `0xDFC3FF` | `0xDFC45F` | `0xDFC517` | `0xDFC413` | `0xDFC8CE` | `0xDFA097` |
| `gc-eu` | `0xDFA5EB` | `0xDFA65B` | `0xDFA70F` | `0xDFA637`, `0xDFA6EB` | `0xDFAAAE` | `0xDF8817` |
| `gc-eu-mq` | `0xDFA5CB` | `0xDFA63B` | `0xDFA6EF` | `0xDFA617`, `0xDFA6CB` | `0xDFAA8E` | `0xDF8777` |

## PRESS START offsets

| Profile | Loop 1 | Loop 2 | Gap | String | X |
|---------|--------|--------|-----|--------|---|
| `ntsc-1.0` | `0xE6EBCB` | `0xE6EC9F` | `0xE6EB87` | `0xE6EE74` | `0xE6C2FF` |
| `ntsc-1.1` | `0xE6EF0B` | `0xE6EFDF` | `0xE6EEC7` | `0xE6F1B4` | `0xE6C63F` |
| `ntsc-1.2` | `0xE6F10B` | `0xE6F1DF` | `0xE6F0C7` | `0xE6F3B4` | `0xE6C83F` |
| `pal-1.0` | `0xE6EE63` | `0xE6EF37` | `0xE6EE1F` | `0xE6F114` | `0xE6C94F` |
| `pal-1.1` | `0xE6F033` | `0xE6F107` | `0xE6EFEF` | `0xE6F2E4` | `0xE6CB1F` |
| `gc-us` | `0xDFC5FB` | `0xDFC6D3` | `0xDFC5D7`, `0xDFC6AF` | `0xDFC86C` | `0xDFA0E7` |
| `gc-us-mq` | `0xDFC657` | `0xDFC733` | `0xDFC59B` | `0xDFC8DC` | `0xDFA047` |
| `gc-eu` | `0xDFA84B` | `0xDFA923` | `0xDFA827`, `0xDFA8FF` | `0xDFAABC` | `0xDF87C7` |
| `gc-eu-mq` | `0xDFA82B` | `0xDFA903` | `0xDFA807`, `0xDFA8DF` | `0xDFAA9C` | `0xDF8727` |

## Reset behavior

The script stores the original values for each supported ROM profile.

| Reset option | Restores |
|--------------|----------|
| `--reset-nocontroller` | `NO CONTROLLER` string, pointer, loop counters, gap, and X |
| `--reset-pressstart` | `PRESS START` string, loop counters, gap, and X |
| `--reset-all` | Both title-screen messages |

## Safety checks

Before writing text, the script verifies that:

| Check | Purpose |
|-------|---------|
| Build-data signature is present | Selects the correct ROM profile |
| Text length is within the supported limit | Prevents overwriting neighboring data |
| Only `A-Z` characters are used | Ensures each character maps to a known title-screen font index |
| At most one space is used | Keeps the gap-control byte unambiguous |
| X values are between `0` and `255` | Ensures the horizontal position fits in one byte |

## Usage

The ROM is patched in place.

Edit only `NO CONTROLLER`:

    python3 oot_title_text.py input.z64 --nocontroller "KONTROLL SAKNAS"

Edit only `PRESS START`:

    python3 oot_title_text.py input.z64 --pressstart "TRYCK START"

Edit both messages in one command:

    python3 oot_title_text.py input.z64 --nocontroller "KONTROLL SAKNAS" --pressstart "TRYCK START"

Edit text and horizontal position:

    python3 oot_title_text.py input.z64 --nocontroller "KONTROLL SAKNAS" --nocontroller-x 88 --pressstart "TRYCK START" --pressstart-x 104

Move only the horizontal positions:

    python3 oot_title_text.py input.z64 --nocontroller-x 88 --pressstart-x 104

Reset both messages:

    python3 oot_title_text.py input.z64 --reset-all

## Requirements

Python 3. No external packages required.
