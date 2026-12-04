#!/usr/bin/env python3
"""Entry #265: u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6.

Writes one original Indonesian short story ("Perahu Kertas Nenek") to
/output/entry.txt. Deterministic: no network, no randomness, no time
dependence. The story is the builder's own original work, written in
this session for this bounty.

Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
not only white space. This story is 800 characters.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import sys

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

STORY = """Perahu Kertas Nenek

Setiap senja, Nenek melipat perahu kertas di beranda. Di tiap perahu ia menulis satu nama \u2014 nama orang-orang yang direnggut sungai \u2014 lalu melepaskannya ke air.

"Kenapa, Nek?" tanya Rara, tujuh tahun, sambil menahan perahu terakhir agar tak hanyut dulu.

"Supaya mereka tahu jalan pulang," jawab Nenek.

Rara tumbuh. Tangan Nenek gemetar, lipatannya miring, namun senja demi senja perahu tetap berlayar. Sampai suatu senja Nenek tak keluar lagi.

Rara melipat sendiri. Di perahu paling putih ia menulis nama Nenek, lalu melepaskannya sambil menangis.

Perahu itu berputar \u2014 lalu melawan arus, kembali ke arah Rara.

Di atasnya terlipat sebuah perahu kecil yang bukan buatannya. Di dalamnya tertulis: "Terima kasih sudah mengantar kami pulang. Sekarang giliranmu menjaga sungai."
"""


def main() -> int:
    text = STORY
    chars = len(text)
    if not (1 <= chars <= 1000):
        print(f"gate FAIL: {chars} characters (need 1-1000)", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate FAIL: whitespace only", file=sys.stderr)
        return 1
    # A complete story needs structure, not one flat block: title plus
    # at least three scenes (paragraphs), and no stray control characters
    # that would survive as invisible bytes in the judged text.
    paragraphs = [p for p in text.split("\n\n") if p.strip()]
    if len(paragraphs) < 4:
        print(f"gate FAIL: only {len(paragraphs)} paragraphs", file=sys.stderr)
        return 1
    if any(ord(c) < 0x20 and c not in "\n" for c in text):
        print("gate FAIL: control character in story", file=sys.stderr)
        return 1
    if not text.rstrip().endswith((".", '"')):
        print("gate FAIL: story does not end on a landing beat", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    tmp = os.path.join(OUTPUT_DIR, ".entry.txt.tmp")
    target = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.replace(tmp, target)
    with open(target, "rb") as f:
        data = f.read()
    assert data.decode("utf-8") == text, "written bytes differ from story"
    print(f"entry: Perahu Kertas Nenek")
    print(f"characters: {chars}")
    print(f"bytes: {len(data)}")
    print(f"wrote: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
