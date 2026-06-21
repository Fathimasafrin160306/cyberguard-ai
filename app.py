import streamlit as st
from datetime import datetime
from core import run_agents

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="CyberGuard AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- THEME STYLE ----------------
st.markdown("""
<style>
    .main {
        background-color: #0e1117;
        color: white;
    }
    .stMetric {
        background-color: #1a1f2e;
        padding: 15px;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🛡️ CyberGuard AI")

page = st.sidebar.radio(
    "Navigate",
    ["🏠 Dashboard", "🚨 Scam", "💼 Job", "🎓 Education"]
)

st.sidebar.markdown("---")

st.sidebar.info("Multi-Agent AI Cyber Security System")

# ---------------- SESSION STATE ----------------
if "message" not in st.session_state:
    st.session_state.message = ""

if "result" not in st.session_state:
    st.session_state.result = None

if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- INPUT (ONLY DASHBOARD) ----------------
if page == "🏠 Dashboard":

    st.title("🛡️ SOC Security Dashboard")

    st.session_state.message = st.text_area(
        "Enter suspicious message",
        height=150,
        placeholder="Paste email / SMS / job offer here..."
    )

    use_api = st.toggle("🌐 Enable Hybrid API Mode")

    if st.button("🚀 Analyze", use_container_width=True):

        if st.session_state.message.strip():

            result = run_agents(st.session_state.message, use_api)
            st.session_state.result = result

            st.session_state.history.append({
                "msg": st.session_state.message,
                "score": result["score"],
                "label": result["label"],
                "time": datetime.now().strftime("%H:%M:%S")
            })

        else:
            st.warning("Enter a message")

    result = st.session_state.result

    if result:

        st.markdown("## 📊 Threat Intelligence Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric("Risk Score", f"{result['score']}/100")
        col2.metric("Risk Level", result["label"])
        col3.metric("Source", result.get("source", "LOCAL"))

        st.markdown("---")

        # ---------------- RISK CHART ----------------
        st.subheader("📊 Risk Analysis Chart")

        st.bar_chart({
            "Type": ["Safe", "Risk"],
            "Score": [100 - result["score"], result["score"]]
        })

        st.markdown("---")

        st.subheader("📜 Recent Activity")

        for item in reversed(st.session_state.history[-5:]):
            st.write(f"🕒 {item['time']} | ⚠️ {item['score']} | {item['label']}")
            st.write(item["msg"][:80])
            st.markdown("---")

# ---------------- SCAM PAGE ----------------
elif page == "🚨 Scam":

    st.title("🚨 Scam Intelligence Center")

    msg = st.session_state.message

    if msg:
        st.code(msg)
        st.warning("Scam analysis is generated from main dashboard result")

    else:
        st.info("Run analysis first")

# ---------------- JOB PAGE ----------------
elif page == "💼 Job":

    st.title("💼 Job Verification Center")

    msg = st.session_state.message

    if msg:
        st.code(msg)
        st.info("Job safety evaluation based on AI agents")
    else:
        st.info("Run analysis first")

# ---------------- EDUCATION PAGE ----------------
elif page == "🎓 Education":

    st.title("🎓 AI Education Center")

    st.markdown("""
    ### 📘 Learn from AI Analysis
    - Scam detection patterns
    - Job fraud awareness
    - Cyber safety rules
    """)

    msg = st.session_state.message

    if msg:
        st.code(msg)
        st.success("AI explains why this message may or may not be risky")
    else:
        st.info("Run analysis first")