"""Copy and optimize generated site images into images/."""
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    import subprocess
    subprocess.check_call(["pip", "install", "pillow", "-q"])
    from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(r"C:\Users\HP\.cursor\projects\c-Users-HP-Desktop-JUS-MO\assets")
DST = ROOT / "images"
DST.mkdir(exist_ok=True)

NAMES = (
    "procede-recolte.jpg",
    "procede-extraction.jpg",
    "procede-embouteillage.jpg",
    "verger-partenaire-1.jpg",
    "verger-partenaire-2.jpg",
)

for name in NAMES:
    src = SRC / name
    if not src.exists():
        print(f"Skip {name}: source not found")
        continue
    img = Image.open(src).convert("RGB")
    img = img.resize((1280, 960), Image.Resampling.LANCZOS)
    out = DST / name
    img.save(out, "JPEG", quality=88, optimize=True, progressive=True)
    print(f"Saved {out.name} ({out.stat().st_size // 1024} Ko)")

print("Done.")
