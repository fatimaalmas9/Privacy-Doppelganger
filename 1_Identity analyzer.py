import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="Identity Analyzer", page_icon="💜", layout="wide")

st.markdown("""
<style>
.stApp {
 background:linear-gradient(135deg,#170b35,#32105c,#160d32);
 color:white;
}
h1,h2,h3,p,label {color:#f5eaff !important;}

.card {
 background:rgba(91,45,140,.28);
 border:1px solid #a78bfa66;
 border-radius:20px;
 padding:20px;
 margin-bottom:15px;
}
.pip {
 text-align:center;
 font-size:65px;
 animation:float 2.5s ease-in-out infinite;
}
@keyframes float {
 0%,100% {transform:translateY(0);}
 50% {transform:translateY(-12px);}
}
.stButton button {
 background:linear-gradient(90deg,#9333ea,#db2777);
 color:white;
 border:0;
 border-radius:12px;
 font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="card">
<h1>🧾 Digital Identity Analyzer</h1>
<p>Discover your digital exposure with Pip!</p>
<div class="pip">🧸</div>
</div>
""", unsafe_allow_html=True)

st.sidebar.header("💜 Privacy Check")
st.sidebar.caption("Use fictional sample information.")

with st.sidebar.form("identity_form"):
    location = st.selectbox(
        "📍 Location visibility",
        ["Not shared","Country","City","Neighborhood"]
    )

    visibility = st.selectbox(
        "👁️ Profile visibility",
        ["Private","Friends only","Public"]
    )

    details = st.selectbox(
        "📋 Personal details shared",
        ["None","Name or photo","School or workplace",
         "Contact details"]
    )

    reuse = st.selectbox(
        "🔗 Same identity across platforms?",
        ["No","Sometimes","Yes"]
    )

    analyze = st.form_submit_button("✨ Analyze my privacy", use_container_width=True)

if not analyze:
    st.markdown("""
    <div class="card">
    <h3>🌸 Ready to explore?</h3>
    <p>Answer four quick questions in the sidebar and let Pip check your digital exposure.</p>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

loc = {"Not shared":0,"Country":5,"City":15,"Neighborhood":25}
vis = {"Private":0,"Friends only":10,"Public":25}
det = {"None":0,"Name or photo":5,"School or workplace":15,"Contact details":25}
rep = {"No":0,"Sometimes":5,"Yes":15}

p1,p2,p3,p4 = loc[location],vis[visibility],det[details],rep[reuse]
score = min(p1+p2+p3+p4,100)

level = (
    "Lower assessed exposure" if score <= 30
    else "Medium assessed exposure" if score <= 60
    else "Higher assessed exposure"
)

if score <= 30:
    mascot = "🥰"
    message = "Yay! Your privacy habits look pretty good!"
elif score <= 60:
    mascot = "🤔"
    message = "Hmm... let's improve a few privacy settings!"
else:
    mascot = "😟"
    message = "Let's fix some risky privacy habits!"

st.markdown(f"""
<div class="card">
<div class="pip">{mascot}</div>
<h2 style="text-align:center">{level}</h2>
<p style="text-align:center">{message}</p>
</div>
""", unsafe_allow_html=True)

c1,c2 = st.columns(2)

with c1:
    st.markdown('<div class="card">',unsafe_allow_html=True)
    st.metric("🔐 Exposure score",f"{score}/100")
    st.progress(score/100)
    st.caption("Higher score means more potential exposure.")
    st.markdown('</div>',unsafe_allow_html=True)

with c2:
    st.markdown('<div class="card">',unsafe_allow_html=True)
    st.metric("📊 Details selected",sum(x>0 for x in [p1,p2,p3,p4]))
    st.caption("Number of answers indicating exposure.")
    st.markdown('</div>',unsafe_allow_html=True)

st.markdown('<div class="card"><h3>📈 Exposure breakdown</h3></div>',unsafe_allow_html=True)

fig = go.Figure(go.Bar(
    x=["Location","Visibility","Details","Identity reuse"],
    y=[p1,p2,p3,p4],
    marker_color=["#a78bfa","#c084fc","#ec4899","#f0abfc"]
))
fig.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="white"),
    height=300,
    yaxis=dict(title="Exposure points",gridcolor="#ffffff22"),
    margin=dict(t=20,b=20)
)
st.plotly_chart(fig,use_container_width=True)

tips = []
if p1 > 0:
    tips.append("📍 Avoid sharing detailed location publicly.")
if p2 > 0:
    tips.append("👁️ Review your profile visibility.")
if p3 > 0:
    tips.append("🔒 Limit personal details on public profiles.")
if p4 > 0:
    tips.append("🔗 Avoid linking the same personal identity everywhere.")

st.markdown('<div class="card"><h3>💡 Pip recommends</h3>',unsafe_allow_html=True)
if tips:
    for tip in tips[:3]:
        st.write(tip)
else:
    st.write("🌸 Keep reviewing your privacy settings regularly!")

st.markdown('</div>',unsafe_allow_html=True)

st.caption("Educational estimate only — not a certified security audit.")