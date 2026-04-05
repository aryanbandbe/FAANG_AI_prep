import streamlit as st
from backend.loader import load_all_data
from backend.engine import get_question
from backend.llm import evaluate_answer, generate_solution

# ---------------- CONFIG ----------------
st.set_page_config(page_title="FAANG Prep AI", layout="wide")

data = load_all_data()

# ---------------- SESSION ----------------
if "question" not in st.session_state:
    st.session_state.question = None

if "attempts" not in st.session_state:
    st.session_state.attempts = 0

if "correct" not in st.session_state:
    st.session_state.correct = 0

if "wrong" not in st.session_state:
    st.session_state.wrong = 0

if "partial" not in st.session_state:
    st.session_state.partial = 0

if "topics" not in st.session_state:
    st.session_state.topics = set()

if "category_stats" not in st.session_state:
    st.session_state.category_stats = {}

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚙️ Controls")

role = st.sidebar.selectbox(
    "Role",
    ["SDE", "Data Scientist", "Product Manager"]
)

if role == "SDE":
    category = st.sidebar.selectbox("Category", ["DSA", "System Design", "Behavioral"])
elif role == "Data Scientist":
    category = st.sidebar.selectbox("Category", ["ML", "SQL", "Statistics", "Behavioral"])
else:
    category = st.sidebar.selectbox("Category", ["Product", "Case Study", "Behavioral"])

if category == "DSA":
    level = st.sidebar.selectbox("Difficulty", ["Beginner", "Intermediate", "Advanced"])
elif category == "System Design":
    level = st.sidebar.selectbox("Difficulty", ["Intermediate", "Advanced"])
else:
    level = None

# ---------------- PROGRESS ----------------
attempts = st.session_state.attempts
correct = st.session_state.correct
wrong = st.session_state.wrong
partial = st.session_state.partial

accuracy = (correct / attempts * 100) if attempts > 0 else 0
topics_covered = len(st.session_state.topics)

readiness = (accuracy * 0.7) + (topics_covered * 2)

st.sidebar.markdown("---")
st.sidebar.subheader("📊 Progress")

st.sidebar.write(f"Attempts: {attempts}")
st.sidebar.write(f"Correct: {correct}")
st.sidebar.write(f"Partial: {partial}")
st.sidebar.write(f"Wrong: {wrong}")
st.sidebar.write(f"Accuracy: {accuracy:.1f}%")

st.sidebar.markdown("### 📚 Topics Covered")
st.sidebar.write(topics_covered)

st.sidebar.markdown("### 🎯 Readiness")

if readiness < 40:
    st.sidebar.error("⚠️ Beginner")
elif readiness < 70:
    st.sidebar.warning("⚡ Improving")
else:
    st.sidebar.success("🔥 Interview Ready")

st.sidebar.write(f"Score: {readiness:.1f}/100")

# ---------------- HEADER ----------------
st.title("💼 FAANG Interview Prep AI")
st.caption("🚀 AI-powered interview prep")

st.markdown(f"### 🎯 Role: {role}")
st.markdown(f"### 📂 Category: {category}")

# ---------------- GENERATE ----------------
if st.button("🚀 Generate Question"):
    q = get_question(data, category, level)
    if q:
        st.session_state.question = q
    else:
        st.error("No question found")

# ---------------- DISPLAY ----------------
if st.session_state.question:
    q = st.session_state.question

    st.markdown("## 🧠 Question")
    st.info(q.get("question"))

    if category == "Behavioral":
        st.markdown(f"**💡 Follow-up:** {q.get('follow_up', '')}")

    if category == "System Design":
        st.markdown("**🧩 Key Areas:**")
        st.write(q.get("key_points", []))

    user_answer = st.text_area("✍️ Your Answer / Code", height=200)

    col1, col2 = st.columns(2)

    # -------- CHECK ANSWER --------
    with col1:
        if st.button("🔍 Check Answer"):
            if not user_answer.strip():
                st.warning("Enter answer first")
            else:
                try:
                    with st.spinner("Analyzing..."):
                        feedback = evaluate_answer(q["question"], user_answer)

                    st.success("📊 Feedback")
                    st.write(feedback)

                    st.session_state.attempts += 1

                    # Track topic
                    topic = q.get("topic", "General")
                    st.session_state.topics.add(topic)

                    # Category stats
                    st.session_state.category_stats[category] = \
                        st.session_state.category_stats.get(category, 0) + 1

                    # 🔥 CORRECT VERDICT PARSING
                    feedback_upper = feedback.upper()

                    if "FINAL_VERDICT: CORRECT" in feedback_upper:
                        st.session_state.correct += 1
                    elif "FINAL_VERDICT: PARTIAL" in feedback_upper:
                        st.session_state.partial += 1
                    elif "FINAL_VERDICT: WRONG" in feedback_upper:
                        st.session_state.wrong += 1
                    else:
                        # fallback (count as wrong if unclear)
                        st.session_state.wrong += 1

                except Exception as e:
                    st.error(f"API Error: {str(e)}")

    # -------- AI SOLUTION --------
    with col2:
        if st.button("💡 Get AI Solution"):
            try:
                with st.spinner("Generating solution..."):
                    solution = generate_solution(q["question"])

                st.success("💡 Solution")
                st.write(solution)

            except Exception as e:
                st.error(f"API Error: {str(e)}")