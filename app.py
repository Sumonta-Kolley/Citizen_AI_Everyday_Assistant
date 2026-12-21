import time
from datetime import datetime

import streamlit as st

from ollama_service import generate_response, generate_stream


st.set_page_config(page_title="Citizen AI • Everyday help", page_icon="✦", layout="wide")

st.markdown("""
<style>
.stApp {background: #f5f7fb; color: #172b3a;}
.block-container {max-width: 1240px; padding-top: 2rem; padding-bottom: 2rem;}
[data-testid="stSidebar"] {background: #edf2f6; border-right: 1px solid #dce5ec;}
h1, h2, h3 {letter-spacing: -0.035em;}
.hero {padding: 2.6rem 2.8rem; border-radius: 24px; color: #fff;
 background: radial-gradient(ellipse at 95% 15%, #216f70 0, transparent 55%),
 linear-gradient(120deg, #112b3b, #13494e); margin: .3rem 0 1.6rem;}
.hero .eyebrow {color: #b4ebe0; font-size: .76rem; letter-spacing: .18em;
 font-weight: 700; margin-bottom: 1rem;}
.hero h1 {color: #fff; font-size: clamp(2rem, 4vw, 3.2rem); line-height: 1.1;
 margin: 0 0 .8rem; padding: 0; font-weight: 750;}
.hero p {color: #d2e5e8; max-width: 580px; font-size: 1.04rem; margin: 0;}
.hero .tags {display: flex; flex-wrap: wrap; gap: .6rem; margin-top: 1.5rem;}
.hero .tag {padding: .3rem .75rem; border: 1px solid #4a777c; border-radius: 99px;
 font-size: .76rem; color: #e4f6f2;}
.brand {font-size: 1.4rem; font-weight: 800; letter-spacing: -.04em; margin: .4rem 0 0;}
.brand span {color: #087f75;}
.section-label {font-size: .7rem; text-transform: uppercase; letter-spacing: .16em;
 color: #527080; font-weight: 700; margin-bottom: .3rem;}
[data-testid="stVerticalBlockBorderWrapper"] > div {border-radius: 18px;}
[data-testid="stButton"] button, [data-testid="stDownloadButton"] button {
 border-radius: 10px; font-weight: 600; min-height: 2.8rem;}
[data-testid="stButton"] button[kind="primary"] {background: #087f75; border-color: #087f75;}
[data-testid="stButton"] button[kind="primary"]:hover {background: #06685f; border-color: #06685f;}
textarea {line-height: 1.6 !important;}
.empty {padding: 2.6rem 1.2rem; text-align: center;}
.empty .spark {font-size: 2.7rem; color: #087f75; margin-bottom: .7rem;}
.empty h3 {font-size: 1.25rem; margin: 0 0 .5rem;}
.empty p {color: #617583; font-size: .94rem; max-width: 360px; margin: 0 auto;}
.footer {color: #617583; font-size: .78rem; text-align: center; padding-top: 1.2rem;}
@media (max-width: 640px) {
 .hero {padding: 1.7rem 1.4rem; border-radius: 18px;}
 .block-container {padding: 1rem;}
}
</style>
""", unsafe_allow_html=True)

SERVICES = {
    "Complaint Writing": ("✍️", "Turn a concern into a clear, respectful complaint.",
        "Write a complaint to the municipality about irregular garbage collection in my area. Use placeholders for my name and address."),
    "Electricity Bill Explanation": ("⚡", "Understand charges, usage, and what to check next.",
        "My electricity usage increased from 180 to 320 units this month. Explain possible reasons and what I should check on my bill."),
    "Water Bill Explanation": ("💧", "Make sense of water charges and meter readings.",
        "My water bill is much higher than last month. Explain how to check meter readings and possible leaks."),
    "Formal Application Writing": ("📄", "Create a well-structured application for everyday needs.",
        "Write a formal application to my college principal requesting three days of leave. Use placeholders for dates and personal details."),
    "Banking Terminology": ("🏦", "Get simple explanations of unfamiliar banking terms.",
        "Explain the difference between a savings account, fixed deposit, and recurring deposit with simple examples."),
    "Daily Life Assistance": ("🌿", "Find practical help for your everyday questions.",
        "Help me create a realistic weekly study schedule with time for classes, revision, exercise, and rest."),
}

st.session_state.setdefault("history", [])
st.session_state.setdefault("question", "")


def use_example():
    st.session_state.question = SERVICES[st.session_state.category][2]


def clear_history():
    st.session_state.history = []


def as_text(item):
    return (f"Citizen AI | {item['category']}\n\n"
            f"QUESTION\n{item['question']}\n\nANSWER\n{item['answer']}\n")


with st.sidebar:
    st.markdown('<div class="brand">✦ Citizen<span>AI</span></div>', unsafe_allow_html=True)
    st.caption("A little clarity for everyday life.")
    st.divider()
    st.subheader("Your preferences")
    streaming = st.toggle("Stream responses", value=True,
                          help="Show the answer as it is generated.")
    st.caption("Fine-tune how your assistant responds.")
    with st.expander("Model settings", expanded=False):
        temperature = st.slider("Temperature", 0.0, 2.0, 1.0, 0.1,
                                help="Lower values usually give more focused answers.")
        top_p = st.slider("Top P", 0.1, 1.0, 0.95, 0.05)
        top_k = st.slider("Top K", 1, 100, 64)
        num_predict = st.number_input("Maximum output tokens", 50, 2000, 500, step=50)
        num_ctx = st.selectbox("Context window", [2048, 4096, 8192, 16384], index=1,
                               help="Larger windows require more memory.")
    st.divider()
    st.markdown("**How it works**")
    st.caption("1. Choose a service\n\n2. Describe what you need\n\n3. Generate and save your answer")
    st.info("Be specific about the situation, desired tone, and any details to include.", icon="💡")
    st.caption("Session history is temporary. Download anything you want to keep.")

st.markdown("""
<section class="hero">
 <div class="eyebrow">YOUR EVERYDAY AI COMPANION</div>
 <h1>Everyday questions.</h1>
 <p>Write confidently, understand your bills, and simplify the small things
 that make a big difference.</p>
 <div class="tags"><span class="tag">6 helpful services</span>
 <span class="tag">Powered by Ollama</span><span class="tag">Made for everyday life</span></div>
</section>
""", unsafe_allow_html=True)

workspace_tab, history_tab = st.tabs(["✦  Your assistant", "↺  Conversation history"])

with workspace_tab:
    left, right = st.columns([1, 1.2], gap="large")
    with left, st.container(border=True):
        st.markdown('<div class="section-label">01 / Your request</div>', unsafe_allow_html=True)
        st.subheader("What can we help with?")
        category = st.selectbox("Choose a service", list(SERVICES), key="category",
                               format_func=lambda name: f"{SERVICES[name][0]}  {name}")
        st.caption(SERVICES[category][1])
        st.button("Try an example", on_click=use_example, use_container_width=True)
        question = st.text_area("Describe your problem", key="question", height=210,
                                placeholder="Tell me a little about your situation…")
        st.caption("Include relevant details. Use placeholders for personal information.")
        submitted = st.button("Generate my answer  →", type="primary", use_container_width=True)

    with right, st.container(border=True):
        st.markdown('<div class="section-label">02 / A little clarity</div>', unsafe_allow_html=True)
        st.subheader("Your AI response")
        response_area = st.empty()
        meta_area = st.empty()
        request_failed = False

        if submitted:
            if not question.strip():
                st.warning("Describe your problem first, or try an example.")
            else:
                started = time.perf_counter()
                args = (category, question.strip(), temperature, top_p, top_k, num_predict, num_ctx)
                try:
                    with response_area.container():
                        with st.spinner("Preparing your answer…"):
                            if streaming:
                                answer = st.write_stream(generate_stream(*args))
                            else:
                                answer = generate_response(*args)
                                st.markdown(answer)
                    if not isinstance(answer, str) or not answer.strip():
                        raise ValueError("The service returned no text. Try increasing the output token limit.")
                    st.session_state.history.append({
                        "category": category, "question": question.strip(), "answer": answer,
                        "created_at": datetime.now().strftime("%d %b %Y, %H:%M"),
                        "seconds": round(time.perf_counter() - started, 1),
                    })
                except Exception as exc:
                    request_failed = True
                    response_area.empty()
                    st.error("The response could not be completed. Check that Ollama is running and your configured model is installed, then retry.")
                    with st.expander("Troubleshooting details"):
                        st.text(str(exc))
                        st.code("ollama list\n# If the Ollama server is stopped:\nollama serve", language="bash")
                 

        if st.session_state.history and not request_failed:
            latest = st.session_state.history[-1]
            response_area.markdown(latest["answer"])
            meta_area.caption(f"Latest answer · {latest['category']} · {latest.get('seconds', '—')}s")
            st.download_button("↓ Download answer", as_text(latest), "citizen_ai_answer.txt",
                               mime="text/plain", use_container_width=True)
        elif not request_failed:
            response_area.markdown("""
            <div class="empty"><div class="spark">✦</div>
            <h3>A helpful answer starts here</h3>
            <p>Choose a service and share your question. Your response will appear in this space.</p></div>
            """, unsafe_allow_html=True)

with history_tab:
    st.subheader("Your previous conversations")
    st.caption("Saved for this browser session. Each request is independent; earlier answers are not sent to the model.")
    if not st.session_state.history:
        st.info("No conversations yet. Your completed answers will appear here.")
    else:
        download_col, clear_col = st.columns(2)
        with download_col:
            transcript = "\n\n" + ("\n\n" + "─" * 40 + "\n\n").join(
                as_text(item) for item in st.session_state.history)
            st.download_button("↓ Download all conversations", transcript, "citizen_ai_history.txt",
                               mime="text/plain", use_container_width=True)
        with clear_col:
            st.button("Clear conversation history", on_click=clear_history, use_container_width=True)
        for item in reversed(st.session_state.history):
            title = item["question"].replace("\n", " ")
            with st.expander(title[:100] + ("…" if len(title) > 100 else "")):
                st.caption(f"{item['category']} · {item.get('created_at', '')}")
                st.markdown("**Your question**")
                st.write(item["question"])
                st.markdown("**Assistant**")
                st.markdown(item["answer"])

st.markdown('<div class="footer">Citizen AI · Built with Python, Streamlit &amp; Ollama | Made by Sumonta Kolley </div>', unsafe_allow_html=True)
