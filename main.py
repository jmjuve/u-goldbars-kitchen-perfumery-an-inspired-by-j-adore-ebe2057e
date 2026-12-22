import os

ENTRY = """Golden Hour — original, inspired by J'adore's public notes; one 30g bottle
TOP: pear 0.5g, melon 0.3g, magnolia 0.4g, peach 0.4g, mandarin 0.5g, bergamot 0.5g (oils/accords)
HEART: jasmine absolute 0.7g, lily-of-the-valley 0.5g, tuberose absolute 0.4g, freesia 0.3g, rose absolute 0.4g, orchid 0.2g, plum 0.3g, violet leaf absolute 0.2g
BASE: white musk 0.8g, vanilla absolute 0.5g, cedarwood 0.3g, blackberry 0.2g
Perfumer's alcohol 22.6g; total 30.0g.
On a 0.1g scale, weigh absolutes and musk into a glass bottle with half the alcohol; swirl till dissolved. Add base, heart, top, then rest of alcohol; cap, shake 30s. Macerate dark/cool 14 days, shaking daily; rest 48h, judge on a paper strip at 0/15/60 min: juicy pear-melon citrus into lush jasmine-tuberose over warm vanilla musk. Patch test: 1 spray inside elbow, wait 24h; skip if itching/redness. Keep from flame/eyes/broken skin."""

assert len(ENTRY) <= 900, f"entry is {len(ENTRY)} chars, over the 900 cap"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
