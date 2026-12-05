import io
import streamlit as st
import plotly.graph_objects as go
from PIL import Image
from agents.orchestrator import run_pipeline
from agents.vision import redness_overlay
from data.products import CONCERN_LABELS

st.set_page_config(page_title="SkinWise", page_icon="✨", layout="wide")

# ---------- Theme ----------
st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #fff1f5 0%, #f3e8ff 50%, #e0f2fe 100%); }
.hero { padding: 28px 32px; border-radius: 24px; color: white;
        background: linear-gradient(120deg, #ec4899, #8b5cf6, #3b82f6);
        box-shadow: 0 10px 30px rgba(139,92,246,.35); margin-bottom: 18px; }
.hero h1 { margin: 0; font-size: 2.4rem; color: white; }
.hero p { margin: 6px 0 0; opacity: .92; }
.card { background: rgba(255,255,255,.88); border-radius: 18px; padding: 18px 20px;
        box-shadow: 0 4px 16px rgba(0,0,0,.08); margin-bottom: 14px; color: #1f2937; }
.chip { display: inline-block; padding: 5px 14px; margin: 3px; border-radius: 999px;
        background: #ede9fe; color: #6d28d9; font-weight: 600; font-size: .85rem; }
.big { font-size: 2rem; font-weight: 800; color: #7c3aed; }
.pcard { background: white; border-radius: 18px; padding: 16px; min-height: 230px;
         box-shadow: 0 4px 16px rgba(0,0,0,.08); margin-bottom: 14px; color: #1f2937; }
.pcard .emoji { font-size: 2.4rem; }
.pcard .name { font-weight: 700; margin-top: 4px; }
.pcard .meta { color: #6b7280; font-size: .8rem; }
.pcard .price { color: #7c3aed; font-weight: 800; font-size: 1.2rem; margin-top: 6px; }
.match { float: right; background: #dcfce7; color: #166534; border-radius: 999px;
         padding: 2px 10px; font-size: .75rem; font-weight: 700; }
.step { background: rgba(255,255,255,.9); border-left: 6px solid #8b5cf6; border-radius: 12px;
        padding: 10px 14px; margin-bottom: 8px; color: #1f2937; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <h1>✨ SkinWise</h1>
  <p>Upload a photo, get your skin reviewed by AI agents, and receive safe, personalised product recommendations.</p>
</div>
""", unsafe_allow_html=True)

# ---------- Sidebar: profile ----------
st.sidebar.header("🧑 Your profile")
allergies_text = st.sidebar.text_input("Allergies (comma separated)", placeholder="e.g. salicylic acid")
pregnant = st.sidebar.checkbox("Pregnant / breastfeeding")
budget = st.sidebar.slider("Max price per product (₹)", 200, 1500, 1000, step=50)
notes = st.sidebar.text_area("Anything else? (optional)", placeholder="e.g. I have dark circles")

profile = {
    "allergies": [a.strip() for a in allergies_text.split(",") if a.strip()],
    "pregnant": pregnant,
    "budget": budget,
    "notes": notes,
}

# ---------- Section 1: upload ----------
st.header("📸 Get your skin reviewed")
up_col, prev_col = st.columns([1.2, 1], gap="large")

with up_col:
    tab_up, tab_cam = st.tabs(["⬆️ Upload a photo", "📷 Take a selfie"])
    with tab_up:
        uploaded = st.file_uploader("Choose a clear, front-facing photo (JPG or PNG)",
                                    type=["jpg", "jpeg", "png"])
    with tab_cam:
        camera = st.camera_input("Look at the camera in natural light")
    photo = uploaded or camera
    st.caption("🔒 Your photo is processed on this computer and is not stored.")

img = None
if photo is not None:
    img = Image.open(io.BytesIO(photo.getvalue())).convert("RGB")

with prev_col:
    if img is not None:
        st.image(img, caption="Your photo", use_container_width=True)
        if st.button("🔍 Review my skin & recommend products", type="primary",
                     use_container_width=True):
            with st.spinner("Vision, Guardrail, Retriever and Planner agents are working..."):
                st.session_state["image"] = img
                st.session_state["result"] = run_pipeline(img, profile)
    else:
        st.info("👈 Upload or take a photo to begin.")

# ---------- Section 2: results ----------
res = st.session_state.get("result")
if res:
    a = res["analysis"]
    st.divider()
    st.header("🧬 Your skin review")

    c1, c2, c3 = st.columns(3)
    c1.markdown(f"<div class='card'>Skin type<div class='big'>{a['skin_type'].title()}</div></div>", unsafe_allow_html=True)
    c2.markdown(f"<div class='card'>Photo confidence<div class='big'>{a['confidence']:.0f}%</div></div>", unsafe_allow_html=True)
    c3.markdown(f"<div class='card'>Agents finished in<div class='big'>{res['total_ms']:.0f} ms</div></div>", unsafe_allow_html=True)

    for n in a["notes"]:
        st.warning(n)
    for f in res["risk"]["flags"]:
        st.error("👩‍⚕️ " + f)

    chart_col, info_col = st.columns([1.1, 1], gap="large")
    with chart_col:
        labels = list(a["scores"].keys())
        values = [round(v) for v in a["scores"].values()]
        fig = go.Figure(go.Scatterpolar(
            r=values + values[:1], theta=labels + labels[:1],
            fill="toself", line=dict(color="#8b5cf6"), fillcolor="rgba(139,92,246,.35)"))
        fig.update_layout(polar=dict(radialaxis=dict(range=[0, 100])), showlegend=False,
                          height=360, margin=dict(l=40, r=40, t=20, b=20),
                          paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)
    with info_col:
        chips = "".join(f"<span class='chip'>{CONCERN_LABELS.get(c, c)}</span>" for c in a["concerns"])
        st.markdown(f"<div class='card'><b>Main concerns</b><br>{chips}</div>", unsafe_allow_html=True)
        st.markdown("#### Advisor note")
        st.markdown(res["explanation"])
        with st.expander("Redness heat-map"):
            st.image(redness_overlay(st.session_state["image"]),
                     caption="Pink areas = higher redness", use_container_width=True)

    # ---------- Section 3: recommendations ----------
    st.divider()
    st.header("Recommended for you")
    if res["removed"]:
        with st.expander(f"{len(res['removed'])} product(s) hidden for your safety"):
            for r in res["removed"]:
                st.write("• " + r)

    top = res["ranked"][:6]
    if not top:
        st.info("No products match your filters. Try raising the budget in the sidebar.")
    for row_start in range(0, len(top), 3):
        cols = st.columns(3)
        for col, p in zip(cols, top[row_start:row_start + 3]):
            col.markdown(f"""
            <div class="pcard">
              <span class="match">{p['score']:.0f}% match</span>
              <div class="emoji">{p['emoji']}</div>
              <div class="name">{p['name']}</div>
              <div class="meta">{p['brand']} · {p['category']}</div>
              <div class="meta" style="margin-top:6px">{p['reason']}</div>
              <div class="price">₹{p['price']}</div>
            </div>""", unsafe_allow_html=True)

    # ---------- Section 4: routine ----------
    st.header("Your daily routine")
    am_col, pm_col = st.columns(2, gap="large")
    for col, title, key in [(am_col, "Morning", "AM"), (pm_col, "Night", "PM")]:
        with col:
            st.subheader(title)
            for i, s in enumerate(res["routine"][key], 1):
                p = s["product"]
                st.markdown(f"<div class='step'><b>{i}. {s['step']}</b><br>{p['emoji']} {p['name']} (₹{p['price']})</div>",
                            unsafe_allow_html=True)
    if res["routine"]["Weekly"]:
        st.subheader("Weekly treat")
        for s in res["routine"]["Weekly"]:
            p = s["product"]
            st.markdown(f"<div class='step'><b>{s['step']}</b><br>{p['emoji']} {p['name']} (₹{p['price']})</div>",
                        unsafe_allow_html=True)

    st.caption(res["disclaimer"])