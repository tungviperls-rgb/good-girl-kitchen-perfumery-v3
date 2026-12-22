"""Good Girl-inspired DIY hair & body mist recipe (make.fun entry v3)."""

import os

ENTRY = """Good Girl-Inspired Hair & Body Mist (50 g, 5% scent)
Inspired-by DIY only. Use alcohol-soluble, skin-safe fragrance oils:
Top: almond 0.30 g, coffee 0.30 g
Heart: tuberose 0.50 g, jasmine sambac 0.50 g
Base: tonka bean 0.30 g, cacao 0.20 g, vanilla 0.40 g
Scent total 2.50 g; perfumer's alcohol 42.50 g; distilled water 5.00 g; batch 50.00 g.
1. Weigh on a 0.01 g scale. Sanitise a 50 ml glass spray bottle, add fragrance oils, swirl 1 minute.
2. Add alcohol slowly, cap, shake 30 seconds, rest 24 hours.
3. Add water dropwise, shaking as you go; if cloudy, rest 1 more day. Macerate 7 days in a cool, dark cupboard, shaking daily; best after 10-14 days. Label with date and ingredients.
4. Shake gently, then mist 1-2 sprays from 20 cm onto hair ends or body.
Safety: patch-test inner elbow for 24 hours first. Avoid eyes, face, broken/irritated skin; stop if burning/rash occurs. Flammable - keep from heat/flame. External use only; keep from children/pets."""


def main():
    assert len(ENTRY) <= 1000, f"entry too long: {len(ENTRY)} characters"
    assert len(ENTRY.encode("utf-8")) <= 1000, "entry too long in bytes"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
