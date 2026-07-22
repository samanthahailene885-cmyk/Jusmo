"""Prepare JUS'MO product page images."""
from pathlib import Path
import shutil

try:
    from PIL import Image
except ImportError:
    import subprocess
    subprocess.check_call(["pip", "install", "pillow", "-q"])
    from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
IMAGES = ROOT / "images"
MOCKUP = Path(r"C:\Users\HP\.cursor\projects\c-Users-HP-Desktop-JUS-MO\assets\c__Users_HP_AppData_Roaming_Cursor_User_workspaceStorage_empty-window_images_image-c4c1867d-33d1-4fbc-9da8-69ee73e66e3e.png")

IMAGES.mkdir(exist_ok=True)

# Copy hero images to descriptive names
copies = {
    "hero-mangue-bg.jpg": "jusmo-mangue-verger.jpg",
    "hero-mangue-bg-2.jpg": "jusmo-mangue-qualite.jpg",
    "hero-mangue-bg-3.jpg": "jusmo-verger-coucher.jpg",
}
for src, dst in copies.items():
    s = IMAGES / src
    d = IMAGES / dst
    if s.exists() and not d.exists():
        shutil.copy2(s, d)
        print(f"Copied {src} -> {dst}")

# Crop product bottles from mockup (right third column)
if MOCKUP.exists():
    img = Image.open(MOCKUP)
    w, h = img.size
    # Approximate crop: right column image area (skip title, get image portion)
    left = int(w * 0.67)
    top = int(h * 0.12)
    right = int(w * 0.98)
    bottom = int(h * 0.52)
    product = img.crop((left, top, right, bottom))
    out = IMAGES / "jusmo-bouteilles.jpg"
    product.convert("RGB").save(out, quality=92)
    print(f"Saved {out}")

    # Also crop left and middle if hero copies missing originals
    crops = [
        ("jusmo-mangue-arbre.jpg", 0.02, 0.12, 0.33, 0.52),
        ("jusmo-mangue-fraiche.jpg", 0.35, 0.12, 0.65, 0.52),
    ]
    for name, l, t, r, b in crops:
        c = img.crop((int(w * l), int(h * t), int(w * r), int(h * b)))
        c.convert("RGB").save(IMAGES / name, quality=92)
        print(f"Saved {name}")

print("Done.")
