import os

# Scene-locked animation prompt formula for "Milo the Orange Cat and
# the Rain Lantern": a verbatim character lock, fixed seed/reference
# workflow, locked look and sound, a six-scene rainy-street arc, and
# a drift-rejection QA gate so Milo never changes between scenes.
ENTRY = """LOCK verbatim every prompt: "Milo, chubby orange tabby, 2.5 heads tall, round head, cream muzzle/belly/paws, 3 forehead stripes, ringed tail, amber eyes, pink nose, torn left ear, teal scarf only, matte 3D clay."
Hero sheet (front/side/3-4, grey) approved once = character ref + seed 4217 every shot; image-to-video only. Fixed: 16:9 1920x1080, 24fps, 4s/clip, motion 3/10, CFG 7, 35mm locked/slow-dolly cam. Negative: extra limbs, morphing, stripe/scarf change, text, photoreal.
Look: #2B3A4A rainy cobbles/reflections; lantern #F2A541 sole warm light + rim on Milo.
Scenes: 1 wide alley shakes rain; 2 paw finds dark lantern; 3 nose-tap, flicker-on; 4 glow parts rain, follows; 5 puddle reflection, look up; 6 doorstep ember-fade, curls round it.
Sound (reuse stems): rain -18dB, 120Hz lantern hum -24dB swelling S3, felt piano 72bpm C major, no voice, splashes on steps.
QA frame-1 x6: stripes/ear/scarf/proportions identical or regen same seed; lantern screen-right, rain L>R, hum unbroken."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
