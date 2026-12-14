"""Lock the Character, Lock the Look.

Writes the formula (996 characters, within the 1,000-character
limit) to /output/entry.txt for the make.fun judge, which compares
entries pairwise on character consistency, sound and lip-sync, visual
quality, reusability and clarity.
"""

ENTRY = 'LOCK-LOOK (original character)\n1 ANCHORS: one sheet (front/side/back, 6 expressions). Paste 7 anchors verbatim in each prompt: face, hair, outfit, 3-colour palette (hex), proportions, signature prop, style. Version it (MILO_v3); never redesign mid-film.\n2 SHOT: [anchors]+one action+camera (lens/angle/move)+setting+lighting+style. Negative: new face, extra fingers, outfit change, text. One action per 3-5s shot.\n3 CONTINUITY: same seed family; sheet as character reference (0.7-0.85) or LoRA on 15-25 sheet crops; chain first-frame=prev last-frame; wardrobe/props/backgrounds from fixed asset list.\n4 VOICE: one voice ID, fixed pitch/speed; record lines first, lip-sync to audio; one room tone, music -18 LUFS, one SFX library.\n5 QC: 1080p24; check face/hair/outfit/palette, flicker, hands; upscale last. Fail: redo that shot only, same seed, one variable changed.\nFIX: drift→raise ref weight, shorten shot; outfit swap→outfit anchor first; voice wobble→re-render line, never re-clone mid-film.'


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
