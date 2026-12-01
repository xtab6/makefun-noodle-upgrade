"""One Pack, One Seriously Upgraded Bowl.

Writes a single complete recipe for upgrading one pack of instant noodles
to /output/entry.txt (1-1000 chars, UTF-8). Stdlib only, deterministic.
"""

import hashlib
import os
import sys

ENTRY = """THE GOLDEN BOWL - one pack instant noodles, upgraded.

BROTH: 500 ml water, seasoning sachet, 1 tsp miso, 1 tsp peanut butter, 1/2 tsp chilli crisp, 1 tsp rice vinegar, 1 tsp sesame oil.
PROTEIN: 80 g sliced chicken thigh. VEG: 1 spring onion + a handful of spinach. EGG: 1 large egg. TOPPINGS: 1 tsp sesame seeds, 1 lime wedge.

1. Boil water; whisk in miso and peanut butter.
2. Add noodles and seasoning; simmer 2 min, medium heat.
3. Lay chicken on top; cook 2 min more, stirring once.
4. Crack egg into the centre; cover, low heat, 2 min - white set, yolk runny.
5. Off the heat, stir in spinach, vinegar, sesame oil, chilli crisp. Rest 30 sec.
6. Top with onion, seeds and lime. Eat at once.

VARIATIONS: (1) Chicken -> 100 g mushrooms + butter. (2) Peanut butter -> 1 tbsp tahini + paprika.
TIPS: (1) Never boil noodles past 4 min - they finish in the broth. (2) Acid last, off the heat, so broth stays bright. (3) Keep hot water aside; noodles drink broth fast, and it loosens the bowl.
"""

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
ENTRY_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def clean_output_dir(path):
    """Remove only the contents of the output dir, never the dir itself."""
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        full = os.path.join(path, name)
        if os.path.isdir(full) and not os.path.islink(full):
            for root, dirs, files in os.walk(full, topdown=False):
                for f in files:
                    os.remove(os.path.join(root, f))
                for d in dirs:
                    os.rmdir(os.path.join(root, d))
            os.rmdir(full)
        else:
            os.remove(full)


def main():
    data = ENTRY.encode("utf-8")
    if not 1 <= len(data) <= 1000:
        print("entry length %d out of range 1-1000" % len(data), file=sys.stderr)
        return 1
    clean_output_dir(OUTPUT_DIR)
    tmp_path = ENTRY_PATH + ".tmp"
    with open(tmp_path, "wb") as f:
        f.write(data)
    os.replace(tmp_path, ENTRY_PATH)
    with open(ENTRY_PATH, "rb") as f:
        written = f.read()
    if written != data:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print("entry.txt: %d bytes, sha256 %s"
          % (len(written), hashlib.sha256(written).hexdigest()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
