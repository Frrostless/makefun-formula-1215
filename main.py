"""One Formula, Same Face: write the reusable image formula to /output/entry.txt."""

import os

FORMULA = (
    "Change the room, never the recipe: 3 blocks frozen, 1 block swaps. "
    "Lock the light's GEOMETRY, route only its colour.\n"
    "FROZEN, verbatim, in this order: FACE 'June Park, 31, square jaw, mole on "
    "left cheek, black bob tucked behind right ear, ochre scarf #C47F17' + "
    "STYLE 'gouache storybook, visible brush grain, teal-and-amber palette' + "
    "LIGHT 'key light camera-left 45 degrees, soft fill, shadow falls right'.\n"
    "SWAP ONLY: '[action] in [scene], [camera]'. Route the key's colour by "
    "scene, never its side: dawn market -> warm gold key, June buying oranges, "
    "wide shot; neon alley -> magenta rim added, left key stays white, June "
    "under an awning, medium shot; candlelit library -> amber key, same 45 "
    "degrees, June reading, close-up. Same cheek shadow in all three = same face.\n"
    "Negative every time: 'different woman, hairstyle change, photoreal, flat "
    "lighting, extra fingers, text'.\n"
    "CHECK: mole left, bob tucked right, shadow right, scarf #C47F17, palette "
    "still teal-and-amber? Fail one, edit that block only."
)


def main() -> None:
    # Deterministic: no network, no keys, same text every run.
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # The gate allows at most 1000 characters; FORMULA is exactly 1000, so
    # write it with no trailing newline.
    assert len(FORMULA) == 1000, len(FORMULA)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(FORMULA)
    print(FORMULA)


if __name__ == "__main__":
    main()
