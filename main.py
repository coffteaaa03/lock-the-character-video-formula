"""Write the character-lock AI video formula entry to /output/entry.txt."""

import os

ENTRY = """1 ANCHOR: original ref sheet—front/¾/profile/back, 6 expressions, 4 poses. Anchor line reused verbatim: "[face/mark, hair, outfit, hex palette×3, proportions, signature prop]". Not in the line = will drift.
2 TEMPLATE: "[anchors], [action+expression], [camera/move], [lighting/place], [style]" NEG: "different face/hair/outfit, extra limbs/fingers, morphing, text".
3 HOLD: fixed seed + ref image every shot (high strength) + LoRA/adapter if available; lock wardrobe/prop/background plate; chain last→first frame; cut on action, hold screen direction; ≤5s/shot.
4 VOICE: one profile [age/pitch/accent/pace], one TTS ID, fixed settings. Dialogue first; time shots to lines+0.3s; lip-sync to locked audio; ambience continuous, music −12dB under speech, SFX on action.
5 FINISH: cut→2× upscale→48fps interpolation→deflicker/inpaint; reject drift vs sheet. Export 1080p H.264, −14 LUFS.
FIX: drift→ref↑motion↓; outfit→anchor+negative; flicker→deflicker; lips→re-align; background jump→reuse plate."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
