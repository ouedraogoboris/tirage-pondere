import streamlit as st
import pandas as pd
import random

# ---------------------------------------------------------------------
# 🎨 THEME PREMIUM : CSS Injection
# ---------------------------------------------------------------------

st.set_page_config(page_title="Tirage pondéré Premium", layout="centered")

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
}

body {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.card {
    background: rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(12px);
    border-radius: 18px;
    padding: 25px 30px;
    margin-top: 20px;
    border: 1px solid rgba(255,255,255,0.15);
}

h1 {
    background: linear-gradient(90deg, #ffffff, #c0e4ff);
    -webkit-background-clip: text;
    color: transparent;
    font-weight: 700;
}

button:hover {
    opacity: 0.85;
    transform: scale(1.02);
}

.premium-winner {
    font-size: 32px;
    font-weight: 700;
    color: #fff;
    text-align: center;
    padding: 20px;
    border-radius: 16px;
    margin-top: 20px;
    animation: glow 2s ease-in-out infinite alternate;
    background: rgba(255,255,255,0.12);
    border: 1px solid rgba(255,255,255,0.25);
    backdrop-filter: blur(10px);
}

@keyframes glow {
    from { box-shadow: 0 0 10px #89cff0; }
    to   { box-shadow: 0 0 25px #b3e0ff; }
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------------
# HEADER
# ---------------------------------------------------------------------

st.markdown("""
<div style="text-align:center; margin-bottom:30px;">
    <h1>🎲 Tirage au Sort Pondéré – Version Premium</h1>
    <p style="color:#ffffffaa; font-size:18px; margin-top:-10px;">
        Ultra-rapide • 5M+ lignes • Interface premium
    </p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------------
# Fonction de tirage ultra optimisée + correctif seek(0)
# ---------------------------------------------------------------------

def tirage_pondere_csv(uploaded_file, chunksize=50000):
    uploaded_file.seek(0)  # IMPORTANT : remettre le curseur au début
    winner = None
    best_score = -1
    total = 0

    for chunk in pd.read_csv(uploaded_file, chunksize=chunksize):
        total += len(chunk)
        chunk.columns = ["Nom", "Pondération"]

        for _, row in chunk.iterrows():
            w = float(row["Pondération"])
            if w <= 0:
                continue

            score = random.random() ** (1.0 / w)
            if score > best_score:
                best_score = score
                winner = row["Nom"]

    return winner, total

# ---------------------------------------------------------------------
# UI PRINCIPALE
# ---------------------------------------------------------------------

# Upload zone
st.markdown('<div class="card">', unsafe_allow_html=True)
uploaded_file = st.file_uploader("📂 Importer un fichier CSV (Nom, Pondération)", type=["csv"])
st.markdown("</div>", unsafe_allow_html=True)

if uploaded_file:

    # -------------------
    # APERÇU DES DONNÉES
    # -------------------
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📋 Aperçu (100 lignes)")

    uploaded_file.seek(0)  # IMPORTANT avant le preview
    df_preview = pd.read_csv(uploaded_file, nrows=100)
    df_preview.columns = ["Nom", "Pondération"]

    st.dataframe(df_preview)
    st.markdown("</div>", unsafe_allow_html=True)

    # -------------------
    # ACTIONS (tri + mélange)
    # -------------------
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("⚡ Actions")

    col1, col2 = st.columns(2)

    if col1.button("🔀 Mélanger l'affichage"):
        df_preview = df_preview.sample(frac=1)
        st.dataframe(df_preview)

    if col2.button("🔤 Trier A → Z"):
        df_preview = df_preview.sort_values("Nom")
        st.dataframe(df_preview)

    st.markdown("</div>", unsafe_allow_html=True)

    # -------------------
    # TIRAGE PREMIUM
    # -------------------
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🎰 Tirage pondéré")

    if st.button("🎯 Tirer maintenant", use_container_width=True):
        with st.spinner("Lecture du fichier en streaming…"):
            gagnant, total = tirage_pondere_csv(uploaded_file)

        st.markdown(
            f"""
            <div class="premium-winner">
                🎉 Gagnant : <br><br> 
                <span style="font-size:40px;">{gagnant}</span>
                <br><br>
                <small style="opacity:0.8;">(Analyse effectuée sur {total:,} lignes)</small>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("</div>", unsafe_allow_html=True)
