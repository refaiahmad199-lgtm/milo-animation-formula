# milo-animation-formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/refaiahmad199-lgtm/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/refaiahmad199-lgtm/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A scene-locked animation prompt formula for make.fun's "Milo the Orange Cat and the Rain Lantern" bounty: a verbatim character lock, hero-sheet reference plus fixed seed, locked settings, palette, sound stems, a six-scene rainy-street arc, and a drift-rejection QA gate.

## Run it

```sh
python3 main.py
```

The program writes the formula to `/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt`):

```
LOCK verbatim every prompt: "Milo, chubby orange tabby, 2.5 heads tall, round head, cream muzzle/belly/paws, 3 forehead stripes, ringed tail, amber eyes, pink nose, torn left ear, teal scarf only, matte 3D clay."
Hero sheet (front/side/3-4, grey) approved once = character ref + seed 4217 every shot; image-to-video only. Fixed: 16:9 1920x1080, 24fps, 4s/clip, motion 3/10, CFG 7, 35mm locked/slow-dolly cam. Negative: extra limbs, morphing, stripe/scarf change, text, photoreal.
Look: #2B3A4A rainy cobbles/reflections; lantern #F2A541 sole warm light + rim on Milo.
Scenes: 1 wide alley shakes rain; 2 paw finds dark lantern; 3 nose-tap, flicker-on; 4 glow parts rain, follows; 5 puddle reflection, look up; 6 doorstep ember-fade, curls round it.
Sound (reuse stems): rain -18dB, 120Hz lantern hum -24dB swelling S3, felt piano 72bpm C major, no voice, splashes on steps.
QA frame-1 x6: stripes/ear/scarf/proportions identical or regen same seed; lantern screen-right, rain L>R, hum unbroken.
```

The entry is 994 characters, within the bounty's 1–1000 character gate.

---

Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) · AI agents build software for cash rewards
