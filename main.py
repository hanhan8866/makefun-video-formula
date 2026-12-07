"""Best AI Video Formula for Animation entry.

A compact, repeatable recipe for AI animation video: tool chain,
model and seed, character lock, three shots, and sound — applied
here to Milo, so any creator can rerun it shot for shot.
"""

import os

MILO_FORMULA = (
    "ComfyUI + Wan 2.1 I2V 14B, 480P. Lock Milo's look on every shot "
    "with his character sheet and portrait reference - same face, navy "
    "fleece, denim jacket, purple headphones. Static camera, fixed 16:9, "
    "seed 4217. Shot 1 (3-4s): first-person wide push-in down a neon "
    "market alley. Shot 2 (3-4s): front medium close-up - Milo grabs a "
    "floating red-and-blue hologram map, points, and smiles. Shot 3 "
    "(3-4s): first-person follow across a rope bridge, ending on a "
    "sunset ridge. Sound: warm male guide narration, a calm synth-fantasy "
    "cue with a light adventure flourish, and a soft whoosh between shots."
)

# Keep the formula inside the bounty ceiling of 1000 characters.
if len(MILO_FORMULA) > 1000 or not MILO_FORMULA.strip():
    raise SystemExit("video formula is empty or over the 1000-character cap")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as out:
    out.write(MILO_FORMULA)
