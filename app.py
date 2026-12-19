import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Privacy Doppelgänger",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------- THEME ----------
st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at 15% 20%, #482078, transparent 35%),
        radial-gradient(circle at 85% 80%, #54165f, transparent 35%),
        linear-gradient(135deg,#10071f,#1c0d35,#10071f);
    color: #F5EAFE;
}

header, footer {
    visibility: hidden;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.hero {
    text-align: center;
    padding: 20px 10px;
}

.hero h1 {
    color: #E9C5FF;
    font-size: clamp(32px,5vw,55px);
    text-shadow: 0 0 25px #B44CFF;
}

.hero p {
    color: #D8B4FE;
    font-size: 17px;
}

.pip-box {
    text-align: center;
    padding: 12px;
}

.pip-image {
    width: 220px;
    max-width: 90%;
    border-radius: 25px;
    filter: drop-shadow(0 0 20px #B44CFF);
    animation: float 3s ease-in-out infinite;
}

.pip-fallback {
    font-size: 90px;
    animation: float 3s ease-in-out infinite;
}

@keyframes float {
    0%,100% {transform:translateY(0);}
    50% {transform:translateY(-14px);}
}

.pip-message {
    display: inline-block;
    padding: 12px 22px;
    border: 1px solid #C084FC;
    border-radius: 20px;
    background: #281344;
    color: #F5D0FE;
    margin-top: 10px;
}

.feature-card {
    background: linear-gradient(
        145deg,
        rgba(139,92,246,.20),
        rgba(236,72,153,.10)
    );
    border: 1px solid rgba(216,180,254,.55);
    border-radius: 22px;
    padding: 24px 15px;
    min-height: 205px;
    text-align: center;
    box-shadow: 0 0 18px rgba(168,85,247,.15);
    transition: .3s ease;
}

.feature-card:hover {
    transform: translateY(-8px);
    box-shadow: 0 0 28px rgba(192,132,252,.4);
    border-color: #F0ABFC;
}

.feature-icon {
    font-size: 42px;
}

.feature-card h3 {
    color: #F0D5FF;
    font-size: 21px;
}

.feature-card p {
    color: #E9D5FF;
    font-size: 14px;
    min-height: 45px;
}

.stPageLink a {
    border-radius: 14px !important;
    background: linear-gradient(90deg,#9333EA,#DB2777) !important;
    color: white !important;
    border: none !important;
    font-weight: bold !important;
    justify-content: center;
}

.bottom-note {
    text-align: center;
    color: #D8B4FE;
    padding: 25px 0;
    font-size: 17px;
}
</style>
""", unsafe_allow_html=True)


# ---------- HEADER ----------
st.markdown("""
<div class="hero">
    <h1>🔐 Privacy Doppelgänger</h1>
    <p>Discover. Compare. Stay Safe.</p>
    <p>Your digital identity deserves protection.</p>
</div>
""", unsafe_allow_html=True)


# ---------- PIP MASCOT ----------
st.markdown('<div class="pip-box">', unsafe_allow_html=True)

pip_path = Path(__file__).parent / "pip_guardian.png"

if pip_path.exists():
    st.image(str(pip_path), width=220)
else:
    st.markdown(
        '<div class="pip-fallback">🧚🏻‍♀️</div>',
        unsafe_allow_html=True
    )

st.markdown("""
<div class="pip-message">
    Hi! I'm Pip 💜<br>
    Your Little Privacy Guardian!
</div>
""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)


# ---------- FEATURE CARDS ----------
st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3, gap="medium")

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🔍</div>
        <h3>Identity Analyzer</h3>
        <p>Discover how much personal information is exposed.</p>
    </div>
    """, unsafe_allow_html=True)

    st.page_link(
        "pages/1_Identity analyzer.py",
        label="Analyze Identity →",
        use_container_width=True
    )

with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📱</div>
        <h3>App Analyzer</h3>
        <p>Explore app privacy practices and data collection.</p>
    </div>
    """, unsafe_allow_html=True)

    st.page_link(
        "pages/2_APP_Analyzer.py",
        label="Analyze App →",
        use_container_width=True
    )

with col3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">⚖️</div>
        <h3>Compare & Report</h3>
        <p>Compare two apps and generate a privacy report.</p>
    </div>
    """, unsafe_allow_html=True)

    st.page_link(
    "pages/3_ Compare_Report.py",
    label="Compare Apps →",
    use_container_width=True
)


# ---------- FOOTER ----------
st.markdown("""
<div class="bottom-note">
    ✨ Your Privacy Matters ✨<br>
    <small>Powered by curiosity, protected by Pip 💜</small>
</div>
""", unsafe_allow_html=True)