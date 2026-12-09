#!/usr/bin/env python3
# Madam Moiselle, bottled at home: this little program writes one short
# do-it-yourself perfume recipe to entry.txt and then exits quietly.
# It writes to exactly one file and nothing else, needs no network,
# and always produces the same text.

import os

RECIPE = "18 drops T4 orange mandarin bergamot orange blossom H8 Turkish rose jasmine ylang ylang mimosa B6 patchouli white musk vanilla vetiver tonka opoponax, alcohol 10ml. Citrus 7d, rest 14d, shake daily, cold-filter, rest a night. Patch test, no sun, away from kids, flame, label it."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
