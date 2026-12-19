"""Cover photo of the client (assets/presenter/cover.png). The reels themselves show no presenter."""
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent


def cover_photo(day_no=0):
    p = HERE / "assets" / "presenter" / "cover.png"
    return Image.open(p).convert("RGB") if p.exists() else None
