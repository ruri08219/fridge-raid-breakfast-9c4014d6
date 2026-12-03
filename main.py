#!/usr/bin/env python3
"""The Bailout Beans — a 10-minute, high-protein student breakfast.

Writes the recipe to /output/entry.txt. Stdlib only.
One pan, $1.30, 8 minutes, ~30g protein per serving.
"""
import os
import stat

RECIPE = """The Bailout Beans — ~30g protein, $1.30, 1 pan, 8 minutes.

Ingredients: 1/2 tin baked beans (200g), 2 eggs, 1 slice bread, 30g grated cheddar, 1 tsp hot sauce, butter, salt and pepper.

1. Butter the bread and toast it in the dry pan, 1 minute a side. Set aside.
2. Same pan: beans on medium heat, 2 minutes, mash half of them with a fork so they cling to the toast instead of sliding off.
3. Push the beans to one side, crack both eggs into the empty side, fry 2 minutes until the whites set.
4. Pile the beans on the toast, egg on top, cheddar over the hot beans so it melts, hot sauce last.
"""


def main():
    text = RECIPE
    # Gate: UTF-8 text of 1 to 1000 characters, not only whitespace.
    assert 1 <= len(text) <= 1000, "entry length %d outside 1-1000" % len(text)
    assert text.strip(), "entry is only whitespace"
    text.encode("utf-8")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out_path, 0o644)
    # Self-verify: read the file back, compare bytes, assert readable mode.
    with open(out_path, "rb") as f:
        written = f.read()
    assert written == text.encode("utf-8"), "written bytes differ"
    assert stat.S_IMODE(os.stat(out_path).st_mode) == 0o644, "mode is not 0644"
    print("wrote %s: %d chars" % (out_path, len(text)))


if __name__ == "__main__":
    main()
