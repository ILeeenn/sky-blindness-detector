import streamlit as st
import rasterio
import numpy as np
import matplotlib.pyplot as plt

# --- 1. PAGE SETUP ---
st.set_page_config(page_title="Sky Blindness Detector", layout="wide")

# --- 2. COSMIC UI (MASKED STYLING IN PUBLIC VERSION) ---
def apply_cosmic_ui():
    # [MASKED IN PUBLIC VERSION]: Custom cosmic animations, meteor keyframes,
    # and bespoke glassmorphic styles are maintained in the private repository.
    st.markdown("""
        <style>
        .stApp {
            background-color: #050714;
            color: #ffffff;
        }
        .header-box { text-align: center; margin: 30px 0; }
        .quote { color: #b4beff; font-style: italic; }
        .impact-container {
            background-color: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-radius: 15px;
            padding: 25px;
            margin-top: 30px;
        }
        </style>
    """, unsafe_allow_html=True)

apply_cosmic_ui()

# --- 3. BORTLE & INTEGRITY LOGIC (MASKED IN PUBLIC VERSION) ---
def get_bortle_info(score):
    # [MASKED IN PUBLIC VERSION]: Custom score thresholds and observatory /
    # crescent-observation suitability logic are stored in the private repository.
    if score >= 75:
        return "Dark / Low Light Pollution", "Low artificial light interference; suitable for dark-sky observation."
    elif score >= 45:
        return "Moderate Light Pollution", "Noticeable sky glow; faint celestial objects are harder to spot."
    else:
        return "High Light Pollution", "Strong urban light glow; visibility is limited to bright objects."

def get_integrity(file):
    # [MASKED IN PUBLIC VERSION]: Proprietary pixel normalization & sky-integrity
    # calculation formula is masked in this public release.
    with rasterio.open(file) as src:
        d = src.read(1).astype("float32")
    masked_map = np.zeros_like(d, dtype="float32")
    masked_score = 0.0
    return masked_map, masked_score

# --- 4. APP INTERFACE ---
st.markdown("""
    <div class='header-box'>
        <h1>SKY BLINDNESS DETECTOR</h1>
        <p class='quote'>"Sky blindness is preventing us from seeing the true beauty of our universe."</p>
    </div>
""", unsafe_allow_html=True)

l, r = st.columns([1, 1.8])
with l:
    st.write("### 📤 Upload Satellite Image")
    f = st.file_uploader("", type=["tif", "tiff"])

with r:
    if f:
        m, s = get_integrity(f)
        st.write("### 🔍 Vision Analysis")
        fig, ax = plt.subplots(figsize=(7, 4))
        fig.patch.set_facecolor("none")
        ax.imshow(m, cmap="magma")
        ax.axis("off")
        st.pyplot(fig)

        title, desc = get_bortle_info(s)
        st.metric("STARRY SKY INTEGRITY", f"{s:.1f}%")

        st.markdown(f"""
            <div style="background: rgba(255,255,255,0.08); padding: 20px; border-radius: 12px; border-left: 6px solid #a0b4ff;">
                <h4 style="margin:0; color:white;">{title}</h4>
                <p style="color: #ddd; margin-top:8px; font-size: 15px;">{desc}</p>
            </div>
        """, unsafe_allow_html=True)

# --- 5. IMPACT & SUSTAINABILITY ---
st.markdown("""
    <div class="impact-container">
        <h3>📝 The Impact of Light Pollution & SDG Compliance</h3>
        <p>
            Artificial light at night (ALAN) is a primary driver of <b>'sky blindness'</b>, obscuring our celestial heritage
            and disrupting essential biological rhythms.
        </p>
        <ul>
            <li><b>Ecosystems:</b> Disrupts nocturnal pollinators and migratory patterns.</li>
            <li><b>Human Health:</b> Affects melatonin production and circadian rhythms.</li>
            <li><b>Sustainability:</b> Aligning with SDG 11 & 15 for dark-sky preservation.</li>
        </ul>
    </div>
""", unsafe_allow_html=True)