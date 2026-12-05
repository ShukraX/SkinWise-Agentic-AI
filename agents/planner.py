"""Planner Agent: builds AM/PM routine from recommended products + explanation."""
from utils.llm import ask_llm

AM_ORDER = ["Cleanser", "Toner", "Serum", "Moisturizer", "Sunscreen"]
PM_ORDER = ["Cleanser", "Toner", "Treatment", "Serum", "Eye Care", "Moisturizer"]
WEEKLY = ["Mask"]


def _best(products, category, exclude_names=()):
    for p in products:  # already sorted by score
        if p["category"] == category and p["name"] not in exclude_names:
            return p
    return None


def build_routine(products):
    am, pm, weekly, used_pm = [], [], [], set()
    for cat in AM_ORDER:
        p = _best(products, cat)
        if p:
            am.append({"step": cat, "product": p})
    am_serums = {s["product"]["name"] for s in am if s["step"] == "Serum"}
    for cat in PM_ORDER:
        p = _best(products, cat, am_serums if cat == "Serum" else ())
        if p and p["name"] not in used_pm:
            pm.append({"step": cat, "product": p})
            used_pm.add(p["name"])
    for cat in WEEKLY:
        p = _best(products, cat)
        if p:
            weekly.append({"step": f"{cat} (1-2x / week)", "product": p})
    return {"AM": am, "PM": pm, "Weekly": weekly}


def explain(analysis, routine, profile):
    names = [s["product"]["name"] for part in routine.values() for s in part]
    prompt = (f"Skin type: {analysis['skin_type']}. Concerns: {', '.join(analysis['concerns'])}. "
              f"Allergies: {profile.get('allergies') or 'none'}. Pregnant: {profile.get('pregnant')}. "
              f"Routine products: {', '.join(names)}. "
              "Write a friendly 120-word explanation of why this routine suits the person, "
              "plus 3 short lifestyle tips. No medical claims.")
    out = ask_llm("You are a careful, friendly skincare advisor for a beauty retailer.", prompt)
    if out:
        return out, "LLM (Claude)"
    tips = ("Drink enough water, sleep 7-8 hours, avoid touching your face, and "
            "re-apply sunscreen every 2-3 hours outdoors.")
    return (f"Your skin looks **{analysis['skin_type']}** with focus areas: "
            f"**{', '.join(analysis['concerns'])}**. The routine pairs a gentle cleanser, "
            f"targeted actives and daily SPF so each product supports your main concerns "
            f"without over-stripping the skin barrier. Tips: {tips}"), "Template (offline)"