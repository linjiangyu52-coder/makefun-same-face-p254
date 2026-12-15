#!/usr/bin/env python3
"""Write the reusable same-face image formula to /output/entry.txt.

Gate: 1-1000 characters, so the formula is telegraphic by design: every
phrase is a checkable anchor, the locks are pasted verbatim each run,
and only bracketed slots change. Paraphrasing a lock drifts the face.
"""
import os

TEXT = """SAME FACE: locks verbatim, [slots] only change.
FACE: Wren Okafor,34; oval 1.38:1,cheekbones high,chin narrow; amber eyes 0.46 apart,low brows,4mm scar LEFT brow,mole 8mm under RIGHT eye,broad flat nose,full lips(lower fuller),copper freckles nose/cheeks,jaw-long black 3C bob,ring LEFT helix.
STYLE+LIGHT: Portra 400,fine grain,teal#1F4A4D/rust#B3542E/bone#E8DCC8; 5600K key left 45deg,key:fill 3:1,shadow right,catchlight 10 o'clock; no flash/CGI.
TEMPLATE: [FACE]+[STYLE+LIGHT],[SCENE=ferry deck],[POSE=eye-level,gaze at lens],[WARDROBE=coveralls],[CAMERA=50mm f/2.8]. New character: swap FACE; never edit locks. Neg: lookalike,flipped marks,younger,long hair,plastic skin.
SCENES: 1 ferry deck/coveralls/wrench 2 engine room/shirt/pipes 3 tram stop/raincoat/cobbles. Each: scar L,mole R,bob,left 5600K key.
CHECK(fail=regenerate): scar/mole sides,eye spacing,oval same; freckles/bob/ring; key left,shadow right,catchlight 10,skin neutral; teal/rust/bone,grain+pores; hands 5 fingers; diff=slots.
"""


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(TEXT, end="")
    print(f"[{len(TEXT)} chars]")


if __name__ == "__main__":
    main()
