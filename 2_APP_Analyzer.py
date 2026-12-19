import streamlit as st

st.set_page_config(
    page_title="App Privacy Analyzer",
    page_icon="💜",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#190D2E,#28134A,#100B24);
    color: #F5EAFE;
}
h1, h2, h3 {
    color: #E9D5FF !important;
}
div[data-testid="stForm"] {
    background: #24143D;
    padding: 22px;
    border: 1px solid #7045A0;
    border-radius: 18px;
}
div.stButton > button {
    background: #9B6BDB;
    color: white;
    border: none;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

st.title("💜 App Privacy Analyzer")
st.caption("Let's understand how an app handles your privacy.")

st.info("Pip: Choose what you know. Unknown is a perfectly valid answer! 🦋")

with st.form("privacy_form"):

    app_name = st.text_input(
        "📱 App name",
        placeholder="Example: Instagram"
    )

    st.subheader("Privacy check")

    collection = st.selectbox(
        "Does the app collect more data than necessary?",
        ["Unknown", "Yes", "No"]
    )

    sharing = st.selectbox(
        "Does the app share data with third parties?",
        ["Unknown", "Yes", "No"]
    )

    transparency = st.selectbox(
        "Is its privacy policy unclear?",
        ["Unknown", "Yes", "No"]
    )

    security = st.selectbox(
        "Are important security details missing?",
        ["Unknown", "Yes", "No"]
    )

    controls = st.selectbox(
        "Are user privacy controls limited?",
        ["Unknown", "Yes", "No"]
    )

    evidence = st.text_input(
        "Evidence source (optional)",
        placeholder="Paste a public privacy policy link"
    )

    submitted = st.form_submit_button(
        "🔍 Analyze App",
        use_container_width=True
    )

if submitted:

    if not app_name.strip():
        st.warning("Please enter an app name first.")

    else:
        answers = [
            collection,
            sharing,
            transparency,
            security,
            controls
        ]

        known = [x for x in answers if x != "Unknown"]
        yes_count = known.count("Yes")

        st.divider()
        st.subheader("✨ Privacy findings")

        st.markdown(f"### 📱 {app_name}")

        if known:
            score = round((yes_count / len(known)) * 100)

            st.metric("Assessed risk indicator", f"{score}%")

            if score <= 30:
                st.success(
                    "Pip: Looking good so far! 💜 "
                    "But keep checking your privacy settings."
                )
            elif score <= 60:
                st.warning(
                    "Pip: Hmm, we found some concerns. 👀 "
                    "Let's review them."
                )
            else:
                st.error(
                    "Pip: You're playing a risky game! 😭 "
                    "Review these privacy concerns."
                )

        else:
            st.info(
                "Pip: Not enough information yet. "
                "We need some evidence before judging! 🔎"
            )

        st.write("**Answers recorded:**")

        for question, answer in zip(
            [
                "Data collection",
                "Third-party sharing",
                "Policy transparency",
                "Security details",
                "User controls"
            ],
            answers
        ):
            st.write(f"- {question}: **{answer}**")

        if len(known) < 5:
            st.info(
                f"{5-len(known)} categories are Unknown. "
                "They are not automatically considered safe."
            )

        if evidence.strip():
            st.write("**Evidence source:**", evidence)

        st.caption(
            "Educational indicator based on your selected answers. "
            "Not a verified app security audit."
        )