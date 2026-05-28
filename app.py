import streamlit as st
import google.generativeai as genai
import os

st.set_page_config(page_title="Gemini Chatbot", layout="wide")

# --- Load Custom CSS/JS ---
with open("static/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

with open("static/script.js") as f:
    st.markdown(f"<script>{f.read()}</script>", unsafe_allow_html=True)

st.title("🤖 Gemini Chatbot")

# --- API Key Setup ---
api_key = os.getenv("GEMINI_API_KEY")  # Streamlit Secrets में डालो
if api_key:
    genai.configure(api_key=api_key)

    if "messages" not in st.session_state:
        st.session_state["messages"] = []

    # Show chat history
    for msg in st.session_state["messages"]:
        if msg["role"] == "user":
            st.chat_message("user").write(msg["content"])
        else:
            st.chat_message("assistant").write(msg["content"])

    # User input
    user_input = st.chat_input("Type your message...")
    if user_input:
        st.session_state["messages"].append({"role": "user", "content": user_input})
        st.chat_message("user").write(user_input)

        with st.spinner("Thinking..."):
            # ✅ Model name check
            try:
                model = genai.GenerativeModel("gemini-1.5-pro")  # पहले pro try करो
                response = model.generate_content(user_input)
                reply = response.text
            except Exception:
                model = genai.GenerativeModel("gemini-1.5-flash")  # fallback
                response = model.generate_content(user_input)
                reply = response.text

        st.session_state["messages"].append({"role": "assistant", "content": reply})
        st.chat_message("assistant").write(reply)

        # Text-to-Speech (JS trigger)
        st.markdown(f"<script>readText(`{reply}`)</script>", unsafe_allow_html=True)
else:
    st.error("⚠️ API Key not found. Please set GEMINI_API_KEY in Streamlit Secrets or environment variables.")
