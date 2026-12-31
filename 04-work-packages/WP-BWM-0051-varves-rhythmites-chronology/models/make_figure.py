"""Generate figures/required-multiplier.svg from model arithmetic."""
import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from varve_models import required_multiplier
cases = [(38000, 55000, "Suigetsu interval 38k / 55 kyr"),
         (6000000, 60000, "Green River scale 6M / 60 kyr"),
         (6000000, 55000, "Green River scale 6M / 55 kyr"),
         (6000000, 10000, "Green River scale 6M / 10 kyr")]
W, H, x0 = 760, 300, 300
rows = []
for i, (count, years, label) in enumerate(cases):
    mult, _ = required_multiplier(count, years)
    y = 40 + i * 60
    w = (math.log10(max(mult, 1.0)) / 3.0) * (W - x0 - 90)
    rows.append(f'<text x="10" y="{y+16}" font-size="13" font-family="sans-serif">{label}</text>'
                f'<rect x="{x0}" y="{y}" width="{max(w,3):.0f}" height="22" fill="#4a6fa5"/>'
                f'<text x="{x0+max(w,3)+8:.0f}" y="{y+16}" font-size="13" font-family="sans-serif">{mult:g}x</text>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">'
       f'<rect width="100%" height="100%" fill="white"/>'
       f'<text x="10" y="22" font-size="15" font-family="sans-serif">Required subannual multiplier (log scale), WP-BWM-0051 VAR-02</text>'
       + "".join(rows) + "</svg>")
out = pathlib.Path(__file__).parent.parent / "figures" / "required-multiplier.svg"
out.write_text(svg)
print("wrote", out)
