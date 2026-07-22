"""Extract photos from SOCITA presentation slides into images/."""
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    import subprocess
    subprocess.check_call(["pip", "install", "pillow", "-q"])
    from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
IMAGES = ROOT / "images"
IMAGES.mkdir(exist_ok=True)

ASSETS = Path(r"C:\Users\HP\.cursor\projects\c-Users-HP-Desktop-JUS-MO\assets")
PARTNERS_SLIDE = ASSETS / (
    "c__Users_HP_AppData_Roaming_Cursor_User_workspaceStorage_empty-window_images_"
    "image-58e1bef9-19dd-4ebb-b93d-38d02c1dfc6a.png"
)
PROCESS_SLIDE = ASSETS / (
    "c__Users_HP_AppData_Roaming_Cursor_User_workspaceStorage_empty-window_images_"
    "image-5450a9d4-cd82-4289-849d-7f956f23c8a0.png"
)


def crop(img_path, name, left, top, right, bottom):
    if not img_path.exists():
        print(f"Skip {name}: source not found ({img_path.name})")
        return
    img = Image.open(img_path)
    w, h = img.size
    box = (int(w * left), int(h * top), int(w * right), int(h * bottom))
    out = IMAGES / name
    img.crop(box).convert("RGB").save(out, quality=90, optimize=True)
    print(f"Saved {out.name} ({out.stat().st_size // 1024} Ko)")


if PARTNERS_SLIDE.exists():
    # Images vergers partenaires : générées en haute qualité (voir assets/verger-partenaire-*.jpg)
    pass

if PROCESS_SLIDE.exists():
    # Images procédé : générées en haute qualité (voir assets/procede-*.jpg)
    pass

print("Done.")
