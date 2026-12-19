from datetime import date
import streamlit as st
import plotly.graph_objects as go

st.set_page_config(
    page_title="Privacy Doppelgänger",
    page_icon="🔐",
    layout="wide"
)

# ================= DESIGN =================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#190D2E,#28134A,#100B24);
    color: #F5EAFE;
}
h1,h2,h3 {
    color: #E9D5FF !important;
}
.glass {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(216,180,254,0.35);
    border-radius: 20px;
    padding: 20px;
    margin-bottom: 16px;
}
.pip {
    font-size: 65px;
    text-align: center;
    animation: float 2.5s ease-in-out infinite;
}
@keyframes float {
    0%,100% {transform:translateY(0);}
    50% {transform:translateY(-12px);}
}
.stButton button,
.stDownloadButton button {
    background: linear-gradient(90deg,#9333EA,#DB2777);
    color: white;
    border: none;
    border-radius: 12px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)


# ================= HEADER =================

st.title("⚖️ Privacy Comparison Studio")
st.caption("Compare two applications and explore their privacy indicators.")

st.markdown("""
<div class="glass">
    <div class="pip">🧚🏻‍♀️</div>
    <h3 style="text-align:center;">
        Pip — Your Little Privacy Guardian
    </h3>
    <p style="text-align:center;">
        Let's investigate both apps together! 💜
    </p>
</div>
""", unsafe_allow_html=True)


# ================= QUESTIONS =================

UNK = "Unknown"

WEIGHTS = {
    "Data Collection": 25,
    "Data Sharing": 25,
    "Transparency": 20,
    "Security": 20,
    "User Control": 10
}

LIMIT = "Review app settings and limit unnecessary data sharing."
MISSING = "Check the app's privacy documentation and settings."

QUESTIONS = {
    "Data Collection": [
        ("Collects precise location?", True, LIMIT),
        ("Collects contacts?", True, LIMIT)
    ],
    "Data Sharing": [
        ("Shares data with advertisers?", True, LIMIT),
        ("Sells personal data?", True, LIMIT)
    ],
    "Transparency": [
        ("Policy easy to find?", False, MISSING),
        ("Policy has updated date?", False, MISSING)
    ],
    "Security": [
        ("Two-factor login available?", False, MISSING),
        ("Login alerts available?", False, MISSING)
    ],
    "User Control": [
        ("Can users delete data?", False, MISSING),
        ("Can users export data?", False, MISSING)
    ]
}


# ================= SCORING =================

def calculate_score(answers):

    category_scores = {}
    concerns = []
    unknowns = []
    known_count = 0

    for category, questions in QUESTIONS.items():

        flags = []

        for i, (question, bad, advice) in enumerate(questions):

            answer = answers[(category, i)]

            if answer == UNK:
                unknowns.append(f"{category}: {question}")
                continue

            concern = (answer == "Yes") == bad
            flags.append(concern)

            if concern:
                concerns.append(
                    f"{category}: {question} — {advice}"
                )

        known_count += len(flags)

        if flags:
            category_scores[category] = round(
                sum(flags) / len(flags) * 100
            )
        else:
            category_scores[category] = None

    available = [
        category for category in WEIGHTS
        if category_scores[category] is not None
    ]

    if available:
        total_weight = sum(WEIGHTS[c] for c in available)

        overall = round(
            sum(
                category_scores[c] * WEIGHTS[c]
                for c in available
            ) / total_weight
        )
    else:
        overall = None

    coverage = round(known_count / 10 * 100)

    return (
        category_scores,
        overall,
        coverage,
        concerns,
        unknowns
    )


def risk_label(score):

    if score is None:
        return "Not enough evidence"

    if score <= 30:
        return "Lower assessed concern"

    if score <= 60:
        return "Medium assessed concern"

    return "Higher assessed concern"


# ================= APP INPUTS =================

app_names = []
app_answers = []

col1, col2 = st.columns(2)

for number, column in enumerate([col1, col2]):

    with column:

        st.markdown('<div class="glass">', unsafe_allow_html=True)

        st.subheader(f"📱 Application {number + 1}")

        app_name = st.text_input(
            "Application name",
            value=f"App {number + 1}",
            key=f"app_name_{number}"
        )

        answers = {}

        for category, questions in QUESTIONS.items():

            st.markdown(f"**{category} ({WEIGHTS[category]}%)**")

            for i, (question, bad, advice) in enumerate(questions):

                answers[(category, i)] = st.selectbox(
                    question,
                    [UNK, "Yes", "No"],
                    key=f"answer_{number}_{category}_{i}"
                )

        st.markdown('</div>', unsafe_allow_html=True)

        app_names.append(app_name)
        app_answers.append(answers)


# ================= COMPARE =================

if st.button(
    "⚖️ Compare Applications",
    use_container_width=True
):
    st.session_state["comparison_done"] = True


if st.session_state.get("comparison_done", False):

    results = [
        calculate_score(answers)
        for answers in app_answers
    ]

    differences = []

    for category, questions in QUESTIONS.items():

        for i, (question, bad, advice) in enumerate(questions):

            first = app_answers[0][(category, i)]
            second = app_answers[1][(category, i)]

            if first != second:
                differences.append(
                    f"{question} | "
                    f"{app_names[0]}: {first} | "
                    f"{app_names[1]}: {second}"
                )


    # ================= PIP FINDINGS =================

    st.divider()
    st.subheader("✨ Pip's Findings")

    if min(result[2] for result in results) < 60:
        pip = "🤔"
        message = "I need more evidence before comparing these apps!"

    elif results[0][1] is None or results[1][1] is None:
        pip = "🤔"
        message = "There isn't enough information yet."

    elif results[0][1] < results[1][1]:
        pip = "😊"
        message = f"{app_names[0]} has a lower assessed concern score."

    elif results[1][1] < results[0][1]:
        pip = "😊"
        message = f"{app_names[1]} has a lower assessed concern score."

    else:
        pip = "🤔"
        message = "Both apps have similar assessed scores."

    st.markdown(f"""
    <div class="glass">
        <div class="pip">{pip}</div>
        <h3 style="text-align:center;">{message}</h3>
        <p style="text-align:center;">
            Educational estimate based on entered answers.
        </p>
    </div>
    """, unsafe_allow_html=True)


    # ================= TABS =================

    tab1, tab2, tab3 = st.tabs([
        "📊 Scores",
        "💡 Recommendations",
        "📄 Report"
    ])


    # ================= SCORES =================

    with tab1:

        score_col1, score_col2 = st.columns(2)

        for column, name, result in zip(
            [score_col1, score_col2],
            app_names,
            results
        ):

            with column:

                st.metric(
                    name,
                    "N/A" if result[1] is None
                    else f"{result[1]}/100"
                )

                st.write(risk_label(result[1]))
                st.write(f"Evidence coverage: {result[2]}%")


        chart = go.Figure()

        for name, result in zip(app_names, results):

            chart.add_bar(
                name=name,
                x=list(WEIGHTS.keys()),
                y=[
                    result[0][category]
                    for category in WEIGHTS
                ],
                text=[
                    "Unknown" if result[0][category] is None
                    else f"{result[0][category]}%"
                    for category in WEIGHTS
                ],
                textposition="outside"
            )

        chart.update_layout(
            barmode="group",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#F5EAFE"),
            yaxis=dict(
                range=[0, 120],
                title="Assessed concern percentage"
            ),
            legend=dict(orientation="h")
        )

        st.plotly_chart(
            chart,
            use_container_width=True
        )

        st.subheader("🔎 Differences")

        if differences:
            for difference in differences:
                st.write("• " + difference)
        else:
            st.info("No differences in the answers.")

        if min(result[2] for result in results) < 60:
            st.warning(
                "Evidence coverage is low. "
                "A reliable comparison is not possible yet."
            )


    # ================= RECOMMENDATIONS =================

    with tab2:

        for name, result in zip(app_names, results):

            st.subheader("📱 " + name)

            for concern in result[3]:
                st.warning(concern)

            if not result[3]:
                st.info(
                    "No concerns identified in known answers."
                )

            for unknown in result[4]:
                st.info("Find out: " + unknown)


    # ================= REPORT =================

    with tab3:

        report_lines = [
            "PRIVACY DOPPELGANGER REPORT",
            f"Date: {date.today()}",
            f"Applications: {app_names[0]} and {app_names[1]}",
            ""
        ]

        for name, result in zip(app_names, results):

            report_lines.append(f"APP: {name}")

            score = result[1]

            report_lines.append(
                f"Score: {'N/A' if score is None else str(score) + '/100'}"
            )

            report_lines.append(
                f"Assessment: {risk_label(score)}"
            )

            report_lines.append(
                f"Evidence coverage: {result[2]}%"
            )

            for category in WEIGHTS:

                value = result[0][category]

                report_lines.append(
                    f"{category}: "
                    f"{'Unknown' if value is None else str(value) + '%'}"
                )

            report_lines.append("Recommendations:")

            report_lines.extend(
                [f"- {item}" for item in result[3]]
                or ["- No concerns identified in known answers."]
            )

            report_lines.append("Unknown items:")

            report_lines.extend(
                [f"- {item}" for item in result[4]]
                or ["- None"]
            )

            report_lines.append("")

        report_lines.append("DIFFERENCES")

        report_lines.extend(
            [f"- {item}" for item in differences]
            or ["- No differences"]
        )

        report_lines.extend([
            "",
            "LIMITATIONS",
            "Based only on answers entered by the user.",
            "Unknown items are not counted as safe or unsafe.",
            "Educational estimate, not a certified security audit."
        ])

        report = "\n".join(report_lines)

        st.download_button(
            "⬇️ Download Privacy Report",
            data=report,
            file_name="privacy_report.txt",
            mime="text/plain",
            use_container_width=True
        )

        st.text_area(
            "Report Preview",
            report,
            height=350
        )


# ================= FOOTER =================

st.caption(
    "💜 Privacy Doppelgänger | "
    "Educational privacy assessment, not a certified security audit."
)