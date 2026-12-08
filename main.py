#!/usr/bin/env python3
"""Writes /output/entry.txt (<=1000 chars): scene-locked Milo formula.
Cuts: 1407 -> 1168 -> target ~990. Keep verbatim CAT/SOUND locks + seeds +
5 beats; drop adjectives, shorten verbs. Deterministic, stdlib only.
"""
import pathlib

E = (
"MILO FORMULA — paste CAT+SOUND verbatim every shot; change only [SCENE].\n"
"CAT: small orange tabby, 3 white chin hairs, torn left-ear tip, amber eyes, teal knitted scarf, 4-head proportions, soft-3D, no collar.\n"
"SOUND: rain close droplets+distant patter -18 LUFS; lantern hum warm 180Hz under rain; solo piano 72bpm C-major no vocals; voice none but soft mew S5.\n"
"TOOLS: Runway Gen-4/Kling img2vid, seeds 4101-4105 per scene, 16:9 24fps 5s; brush cat2 rain6 glow3; negative: morph,extra limbs,text,watermark.\n"
"LOOK: wet teal-grey cobbles, one amber lantern practical, f/2.8, 35mm push-in 10%, no mid-shot cut.\n"
"S1 Wide rainy street: Milo L->R under awning; lantern dim.\n"
"S2 Puddle CU: cat taps glass; hum+piano fade in.\n"
"S3 Lit lantern, rain easing: side track, scarf drips, warm fur key.\n"
"S4 Top-down glow path: light pools on stones, steps sync rain.\n"
"S5 Dry dawn: lantern out, Milo asleep round it; one mew, piano end.\n"
"QC reject if ear/scarf/eyes change, rain jumps >2dB, hum shifts, seed repeats."
)
assert 1 <= len(E) <= 1000, len(E)
out = pathlib.Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(E, encoding="utf-8")
print(len(E))
