#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula a studio could hand to a model: a prompt template,
a workflow, the tool chain and its settings, and a scene-by-scene
application to Milo the Orange Cat and the Rain Lantern.
"""
import os

ENTRY = """MILO ANIMATION FORMULA — SCENE-LOCKED
CHARACTER LOCK — paste verbatim in every scene prompt: Milo, a small orange tabby cat, round head, big amber eyes, white chest patch, pink nose, short tail with dark tip, head:body 1:1.2, soft cel-shaded fur. Never reword it.
SOUND LOCK — rain -18dB always; lantern hum 220Hz sine -30dB; piano, D minor, 60bpm; no dialogue; only soft meows.
TEMPLATE: [CHARACTER LOCK] + [scene] + [camera] + [light] + [SOUND LOCK].
SCENES — 1 Rainy street: Milo shelters under an awning, wide shot, teal-blue night. 2 Alley: Milo follows a warm glow, tracking shot. 3 The lantern: close-up, amber rim light, hum swells. 4 Home: Milo carries the lantern home, crane shot, gold light beats the blue rain.
WORKFLOW — 1 Lock a 3-pose character sheet. 2 Kling 2.1, 24fps, 1280x720, cfg 7, seed 42 fixed, motion 5. 3 Render each scene from the template. 4 Topaz upscale to 4K. 5 DaVinci grade: teal shadows, gold highlights, LUFS -14. 6 QC every frame against the sheet and the hum."""

def main():
    out = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {out}: {len(ENTRY)} chars")

if __name__ == "__main__":
    main()
