import os

# Angle chosen: named-character biometric anchors + verbatim locks +
# slot-only scene swaps + reject-if QC (denser than a generic template
# or a checklist-only workflow).
ENTRY = """SAME FACE FORMULA: MARA v1
FACE LOCK verbatim: Mara Vale, 32; oval face, high cheekbones, straight nose, full lip, almond green eyes, thick brows, left-cheek mole, scar in right brow, chin-length black bob+blunt fringe.
STYLE LOCK: editorial 35mm film, soft grain, muted teal/amber only, shallow depth, real skin; no CGI/glam filter.
LIGHT LOCK: diffused key camera-left 45deg, warm 3200K backlight, soft shadows, catchlight 10 o'clock.
TEMPLATE: [FACE]+[STYLE]+[LIGHT], {outfit}, {action} in {scene}, {shot} --ref Mara.jpg --cref 0.85 --seed 4217 --no new face, aging, wig, filter, extra mole
3 SCENES, same Mara (swap {} only): 1{rust raincoat|waiting|dawn alley|medium} 2{cream suit|laughing|sunlit cafe|close-up} 3{navy flight jacket|glancing back|mountain airstrip|wide}
QC reject if: mole/scar/fringe moves; eyes/nose/brows drift; age +3y; key flips/hardens, catchlight moves; palette creeps neon/pink; plastic skin. Fix: restore FACE verbatim, raise cref, regen; never redescribe face."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
