"""Orchestrator: runs the agent pipeline and records a monitoring trace."""
import time
from PIL import Image
from agents.vision import analyze_skin
from agents.recommender import ProductRetriever
from agents.guardrail import pre_check, filter_products, DISCLAIMER
from agents.planner import build_routine, explain

_retriever = ProductRetriever()


def run_pipeline(image, profile, manual_override=None):
    trace = []

    def step(agent, action, fn, summarize):
        t = time.perf_counter()
        try:
            result = fn()
            status = "success"
        except Exception as e:
            result, status = None, f"error: {e}"
        ms = round((time.perf_counter() - t) * 1000, 1)
        trace.append({"agent": agent, "action": action, "status": status,
                      "ms": ms, "summary": summarize(result) if result is not None else "-"})
        if result is None:
            raise RuntimeError(f"{agent} failed: {status}")
        return result

    # 1. Vision agent
    analysis = step("Vision Agent", "Analyse selfie", lambda: analyze_skin(image),
                    lambda r: f"type={r['skin_type']}, concerns={r['concerns']}")

    # Human-in-the-loop: user/expert can correct the AI's estimate
    human_edited = False
    if manual_override:
        if manual_override.get("skin_type"):
            analysis["skin_type"] = manual_override["skin_type"]
            human_edited = True
        if manual_override.get("concerns"):
            analysis["concerns"] = manual_override["concerns"]
            human_edited = True

    # 2. Guardrail pre-check
    risk = step("Guardrail Agent", "Severity pre-check", lambda: pre_check(analysis),
                lambda r: f"human_review={r['needs_human_review']}")

    # 3. Retrieval agent (RAG)
    ranked = step("Retriever Agent", "Search catalog (TF-IDF + rules)",
                  lambda: _retriever.recommend(analysis["skin_type"], analysis["concerns"],
                                               profile.get("notes", ""), profile.get("budget")),
                  lambda r: f"{len(r)} candidates")

    # 4. Guardrail filter
    safe, removed = step("Guardrail Agent", "Allergy / pregnancy filter",
                         lambda: filter_products(ranked, profile),
                         lambda r: f"{len(r[0])} safe, {len(r[1])} removed")

    # 5. Planner agent
    routine = step("Planner Agent", "Build AM/PM routine", lambda: build_routine(safe),
                   lambda r: f"AM={len(r['AM'])}, PM={len(r['PM'])}, weekly={len(r['Weekly'])}")
    text, engine = step("Planner Agent", "Generate explanation",
                        lambda: explain(analysis, routine, profile), lambda r: f"engine={r[1]}")

    return {
        "analysis": analysis, "risk": risk, "ranked": safe, "removed": removed,
        "routine": routine, "explanation": text, "engine": engine,
        "trace": trace, "human_edited": human_edited, "disclaimer": DISCLAIMER,
        "total_ms": round(sum(t["ms"] for t in trace), 1),
    }