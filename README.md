# Scene-Locked Milo: One Cat, One Rain, One Hum

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/BIDGDCB/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/BIDGDCB/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for make.fun competition `u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`.

## Why this formula

Scene-locking is the whole problem in AI animation: the character drifts
between shots. So the entry locks everything that can drift — a verbatim
character string pasted into every prompt, a character sheet as image
reference with fixed seed and style weight, the same negative prompt, a
fixed template order (lock, action, camera, light), and a sound lock (one
rain loop, one piano motif, a 220Hz lantern hum, no dialogue) so the audio
identity survives even when a frame wobbles. The four scenes form a complete
mini-arc (find, chase, shield, dawn) with camera moves specified per shot,
and the QC rule is a hard reject on stripe, scarf, or eye-colour drift —
the three details viewers actually use to recognise Milo.

Run `python3 main.py`; it writes the entry text (947/1000 characters) to `/output/entry.txt`:

> LOCK: 'Milo, chubby orange tabby, cream muzzle/belly, teal scarf, green eyes, 3-head proportions, paper-cut 2D, indigo rain, amber lantern glow' verbatim every prompt + character sheet as image ref, seed 42, same negative: no extra limbs/text/style change. TEMPLATE: [LOCK]+[scene action]+[camera]+[light]. WORKFLOW: storyboard→keyframe (Midjourney --ar 16:9 --sref sheet --sw 250 --seed 42)→animate first/last frame (Runway Gen-4, 5s, camera locked/slow push, motion 3)→upscale 1080p, grade teal/amber. SOUND LOCK: one rain loop -18dB, soft piano motif, lantern hum 220Hz, Milo chirps only, no dialogue; reuse stems, duck -6dB under hum. SCENES: 1 rainy street, Milo finds dim lantern (wide, reflections); 2 puddle chase, scarf drips (tracking); 3 lantern flickers, Milo shields it (close-up, hum rises); 4 dawn, glow lights street, Milo curls beside it (slow pull-back, piano resolves). QC: reject any frame where stripes/scarf/eye colour drift.
