"""Guardrail Agent: allergy/pregnancy filtering, severity escalation, disclaimers."""

PREGNANCY_AVOID = {"retinol", "retinal"}


def pre_check(analysis):
    """Decide whether a human (dermatologist / store expert) should review."""
    s = analysis["scores"]
    flags = []
    if s["Redness"] > 80 or s["Texture / Blemish"] > 85:
        flags.append("Severe-looking irritation/breakouts detected. "
                     "Recommend consulting a dermatologist before using active products.")
    if analysis["confidence"] < 50:
        flags.append("Low photo quality, so human review or a retake is recommended.")
    return {"needs_human_review": bool(flags), "flags": flags}


def filter_products(products, profile):
    """Remove unsafe products. Returns (safe_products, removal_log)."""
    allergies = [a.strip().lower() for a in profile.get("allergies", []) if a.strip()]
    pregnant = profile.get("pregnant", False)
    safe, removed = [], []
    for p in products:
        ings = [i.lower() for i in p["ingredients"]]
        hit = next((a for a in allergies if any(a in i for i in ings)), None)
        if hit:
            removed.append(f"{p['name']}: contains '{hit}' (allergy)")
            continue
        if pregnant and PREGNANCY_AVOID & set(ings):
            removed.append(f"{p['name']}: retinoid not advised in pregnancy")
            continue
        safe.append(p)
    return safe, removed


DISCLAIMER = ("⚠️ This is an AI-generated cosmetic suggestion, not medical advice. "
              "Patch-test new products and consult a dermatologist for persistent skin conditions.")