"""Vision Agent: heuristic skin analysis from a selfie (demo-grade, not medical)."""
import numpy as np
from PIL import Image, ImageOps, ImageFilter


def _clip(x, lo=0.0, hi=100.0):
    return float(max(lo, min(hi, x)))


def _blur(arr2d, radius):
    im = Image.fromarray((np.clip(arr2d, 0, 1) * 255).astype("uint8"))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(radius))).astype(np.float32) / 255


def _prep(img):
    img = ImageOps.exif_transpose(img).convert("RGB")
    img.thumbnail((512, 512))
    return img


def analyze_skin(img):
    """Return skin metrics (0-100), estimated skin type, concerns and photo-quality notes."""
    img = _prep(img)
    w, h = img.size
    face = img.crop((int(w * .2), int(h * .12), int(w * .8), int(h * .88)))  # central region
    arr = np.asarray(face).astype(np.float32) / 255
    r, g, b = arr[..., 0], arr[..., 1], arr[..., 2]
    mx, mn = arr.max(-1), arr.min(-1)
    sat = (mx - mn) / (mx + 1e-6)
    gray = 0.299 * r + 0.587 * g + 0.114 * b

    # rough skin-pixel mask
    mask = (r > g) & (g > b * 0.85) & (mx > 0.2) & (sat > 0.08) & (sat < 0.7)
    coverage = float(mask.mean())
    if coverage < 0.15:
        mask = mx > 0.15
    n = max(int(mask.sum()), 1)

    brightness = float(gray[mask].mean()) if mask.any() else 0.0
    shine = float(((mx > 0.85) & (sat < 0.22) & mask).sum() / n)     # specular highlights
    redness = float((r - g)[mask].mean()) if mask.any() else 0.0     # red dominance
    texture = float((gray - _blur(gray, 2))[mask].std()) if mask.any() else 0.0
    tone_var = float(_blur(gray, 12)[mask].std()) if mask.any() else 0.0

    oil = _clip(shine * 1400)
    red = _clip((redness - 0.08) * 650)
    tex = _clip(texture * 1600)
    pig = _clip(tone_var * 520)
    dry = _clip(35 + tex * 0.45 - oil * 0.5 + (10 if brightness < 0.45 else 0))
    hydration = _clip(100 - dry)

    # skin type estimate
    if oil > 55:
        skin_type = "oily"
    elif oil > 35 and dry > 45:
        skin_type = "combination"
    elif dry > 62:
        skin_type = "dry"
    elif red > 60:
        skin_type = "sensitive"
    else:
        skin_type = "normal"

    concerns = []
    if oil > 55: concerns.append("oiliness")
    if dry > 58: concerns.append("dryness")
    if red > 45: concerns.append("redness")
    if tex > 50 and (oil > 35 or red > 40): concerns.append("acne")
    if pig > 50: concerns.append("pigmentation")
    if tex > 60 and oil < 40: concerns.append("aging")
    if not concerns: concerns.append("dullness")

    notes = []
    if brightness < 0.30: notes.append("Photo is quite dark; results may be unreliable.")
    if brightness > 0.85: notes.append("Photo is overexposed; shine may be overestimated.")
    if coverage < 0.25: notes.append("Little skin detected; centre your face and use natural light.")

    confidence = _clip(90 - 25 * len(notes), 20, 90)

    return {
        "scores": {"Oiliness": oil, "Dryness": dry, "Redness": red,
                   "Texture / Blemish": tex, "Pigmentation": pig, "Hydration": hydration},
        "skin_type": skin_type,
        "concerns": concerns,
        "notes": notes,
        "confidence": confidence,
    }


def redness_overlay(img):
    """Creative visual: highlights red-dominant areas on the photo."""
    img = _prep(img)
    arr = np.asarray(img).astype(np.float32)
    rg = arr[..., 0] - arr[..., 1]
    rg = _blur(np.clip(rg / 255, 0, 1), 3) * 255
    heat = np.clip((rg - 28) / 50, 0, 1)[..., None]
    overlay = np.array([255, 40, 90], dtype=np.float32)
    out = arr * (1 - heat * 0.6) + overlay * heat * 0.6
    return Image.fromarray(out.astype("uint8"))