import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="Two AI Agents", page_icon="🤖", layout="wide")

st.title("🤖 Two AI Agents")
st.caption("Your personal Study Agent and Coding Mentor")

with st.sidebar:
    st.header("Setup")
    try:
        saved_key = st.secrets.get("GOOGLE_API_KEY", "")
    except Exception:
        saved_key = ""
    api_key = saved_key or st.text_input(
        "Google Gemini API key", type="password",
        help="Create a key in Google AI Studio and paste it here."
    )
    model = st.selectbox("AI model", ["gemini-2.5-flash", "gemini-2.0-flash"])
    st.divider()
    st.info("Choose an agent, ask a question, and get a focused answer.")

AGENTS = {
    "📚 Study Agent": (
        "You are a friendly engineering study tutor for an undergraduate AIML student. "
        "Explain concepts in very simple English. When useful, include a short Kannada "
        "meaning, a small example, step-by-step explanation, and exam-ready key points. "
        "Do not make explanations unnecessarily long."
    ),
    "💻 Coding Mentor": (
        "You are a patient programming mentor for a beginner engineering student. "
        "Help with C, C++, Python, Java, DSA, debugging, and lab programs. "
        "Give correct beginner-friendly code, explain important lines, and point out "
        "common errors. Respect any language and method signature the user specifies."
    ),
}

agent = st.radio("Select your AI agent", list(AGENTS.keys()), horizontal=True)
if "messages" not in st.session_state:
    st.session_state.messages = {name: [] for name in AGENTS}

for message in st.session_state.messages[agent]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask your question...")
if prompt:
    if not api_key:
        st.warning("Enter your Gemini API key in the sidebar first.")
        st.stop()

    st.session_state.messages[agent].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            client = genai.Client(api_key=api_key)
            history = st.session_state.messages[agent][:-1]
            contents = []
            for item in history:
                contents.append(types.Content(
                    role="user" if item["role"] == "user" else "model",
                    parts=[types.Part(text=item["content"])]
                ))
            contents.append(types.Content(role="user", parts=[types.Part(text=prompt)]))
            response = client.models.generate_content(
                model=model,
                contents=contents,
                config=types.GenerateContentConfig(
                    system_instruction=AGENTS[agent],
                    temperature=0.4,
                ),
            )
            answer = response.text or "I couldn't generate a response. Please try again."
            st.markdown(answer)
            st.session_state.messages[agent].append(
                {"role": "assistant", "content": answer}
            )
        except Exception as exc:
            st.error(f"Request failed: {exc}")
            st.caption("Check your API key, internet connection, and model availability.")

if st.button("Clear this agent's chat"):
    st.session_state.messages[agent] = []
    st.rerun()
