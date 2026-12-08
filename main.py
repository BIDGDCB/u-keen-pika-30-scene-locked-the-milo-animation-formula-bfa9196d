"""Entry for u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.

A scene-locked animation formula written to /output/entry.txt. The design
attacks character drift from every side: a verbatim lock string in every
prompt, character-sheet reference with fixed seed/style weight, one
negative prompt, a fixed template order, first/last-frame animation with
locked camera, and a sound lock (rain loop, piano motif, 220Hz hum, no
dialogue). Four scenes give a complete arc; QC rejects any stripe, scarf,
or eye-colour drift. The assert enforces the 1000-character limit.
"""
import os

ENTRY = "LOCK: 'Milo, chubby orange tabby, cream muzzle/belly, teal scarf, green eyes, 3-head proportions, paper-cut 2D, indigo rain, amber lantern glow' verbatim every prompt + character sheet as image ref, seed 42, same negative: no extra limbs/text/style change. TEMPLATE: [LOCK]+[scene action]+[camera]+[light]. WORKFLOW: storyboard→keyframe (Midjourney --ar 16:9 --sref sheet --sw 250 --seed 42)→animate first/last frame (Runway Gen-4, 5s, camera locked/slow push, motion 3)→upscale 1080p, grade teal/amber. SOUND LOCK: one rain loop -18dB, soft piano motif, lantern hum 220Hz, Milo chirps only, no dialogue; reuse stems, duck -6dB under hum. SCENES: 1 rainy street, Milo finds dim lantern (wide, reflections); 2 puddle chase, scarf drips (tracking); 3 lantern flickers, Milo shields it (close-up, hum rises); 4 dawn, glow lights street, Milo curls beside it (slow pull-back, piano resolves). QC: reject any frame where stripes/scarf/eye colour drift."
LIMIT = 1000

def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
