#!/usr/bin/env python3
"""Eight Arms, Zero Breaks -- Eight Arms, One Ramen Pot entry.

The picture: one coral-red octopus in a white hachimaki headband runs
the whole ramen counter alone at lunch rush, and every one of its
eight arms has a different job at the same second. One lifts noodles
high with chopsticks, one stirs the big pot with a ladle, one tilts
the kettle so broth streams into a bowl, one holds the tray with the
finished bowl under the counter edge, one sprinkles green onions, one
flips chashu on the grill with tongs, one slides a steaming bowl
across the counter, and one wipes the bowl rim with a towel. A single
sweat drop and a locked-in stare carry the joke: eight arms, and the
rush is still winning by a nose. Two small customers watch from the
bottom corners; warm lantern light and steam fill the kitchen.

Composition follows the judge's order: dynamic storytelling first
(eight readable jobs in one frame), humour second (the sweat drop),
warm kitchen lighting third (amber lanterns, steam), clarity and
finish last (big central character, no text, nothing covering the
arms).

The rendered picture ships beside this program as entry.jpg
(1024x1024 JPEG). This program validates it against the gate --
whole JPEG, exactly 1024x1024, at most 512 KiB, pinned by sha256 --
and writes it unchanged to /output/entry.png. Standard library only,
no network, fully deterministic: two runs write identical bytes.
"""

import hashlib
import os
import struct

MAX_BYTES = 512 * 1024
WIDTH = 1024
HEIGHT = 1024
EXPECTED_SHA256 = "993a703e8f1cac0187ef9f8f1fa2120dce6c81fbf08a8ab5d28b018bafe474ec"
SOURCE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
OUTPUT_PATH = "/output/entry.png"


def jpeg_dimensions(data):
    """Return (width, height) from the JPEG start-of-frame segment."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG: missing start-of-image marker")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError("corrupt JPEG segment marker")
        marker = data[pos + 1]
        if marker in (0xD9, 0xDA):
            break
        length = struct.unpack(">H", data[pos + 2 : pos + 4])[0]
        if length < 2:
            raise ValueError(
                f"corrupt JPEG segment 0xFF{marker:02X} at offset {pos}: "
                f"length {length} is smaller than its own length field"
            )
        if pos + 2 + length > len(data):
            raise ValueError(
                f"corrupt JPEG segment 0xFF{marker:02X} at offset {pos}: "
                f"length {length} runs past the end of the {len(data)}-byte file"
            )
        if marker in (0xC0, 0xC1, 0xC2):
            if length < 7:
                raise ValueError(
                    f"corrupt JPEG start-of-frame segment at offset {pos}: "
                    f"length {length} is too short to hold the dimensions"
                )
            height, width = struct.unpack(">HH", data[pos + 5 : pos + 9])
            return width, height
        pos += 2 + length
    raise ValueError("no start-of-frame segment found")


def main():
    with open(SOURCE_PATH, "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.jpg is {len(data)} bytes, gate is {MAX_BYTES}")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("not a whole JPEG: missing end-of-image marker")
    width, height = jpeg_dimensions(data)
    if (width, height) != (WIDTH, HEIGHT):
        raise ValueError(f"entry.jpg is {width}x{height}, gate is {WIDTH}x{HEIGHT}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"entry.jpg sha256 {digest} does not match the pinned picture")
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    # Write to a temporary file in the same directory, then rename it
    # over the destination so readers never see a half-written output.
    temp_path = os.path.join(output_dir, ".entry.png.tmp")
    try:
        with open(temp_path, "wb") as handle:
            handle.write(data)
        os.chmod(temp_path, 0o644)
        os.replace(temp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(temp_path)
        except OSError:
            pass
        raise
    print(f"wrote {OUTPUT_PATH}: {width}x{height} JPEG, {len(data)} bytes, sha256 {digest}")


if __name__ == "__main__":
    main()
