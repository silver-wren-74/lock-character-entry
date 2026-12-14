# Lock the Character, Lock the Look: writes the 997-char formula to /output/entry.txt
import os

FORMULA = """ONE SEED, ONE FACE, ONE VOICE: character-lock formula
1 SHEET FIRST: 5-view sheet (front,3/4,profile,back,6 expressions) of your original character. Freeze an ANCHOR STRING pasted verbatim in every prompt: face, hair, outfit, 4 palette hexes, head:body ratio. Save ref.png, never redo it.
2 SHOT: "[anchors]+[action]+[shot/angle/move]+[lighting]+[1 style tag]"; negative "face morph,outfit change,extra fingers,watermark"; same seed all shots.
3 LOCKS: ref.png as image ref (IP-Adapter/LoRA w=0.7 if supported); wardrobe/props/bg fixed per scene; cut on action, hold eyeline+screen direction; reject off-sheet frames; regenerate, never patch.
4 VOICE: 1 cloned 30s voice (pitch/pace/accent fixed); dialogue first, lip-sync to it; ambience -24dB, music ducked -12dB, SFX on cuts only; master -14 LUFS.
5 FINISH: upscale 2x, interpolate 24fps, denoise vs flicker; export 1080x1920 H.264 CRF18.
6 FIX: face drift->ref w=0.85; outfit swap->anchors first; lips late->audio +/-2f; flicker->halve motion."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(FORMULA)
