import streamlit as st
import google.generativeai as genai
import os

st.set_page_config(page_title="Gemini Chatbot", layout="wide")

# --- API Key Setup ---
api_key = os.getenv("GEMINI_API_KEY")  # Streamlit Secrets में डालो
genai.configure(api_key=api_key)

st.title("🤖 Gemini Chatbot")

if "messages" not in st.session_state:
    st.session_state["messages"] = []

for msg in st.session_state["messages"]:
    st.chat_message(msg["role"]).write(msg["content"])

user_input = st.chat_input("Type your message...")
if user_input:
    st.session_state["messages"].append({"role": "user", "content": user_input})
    st.chat_message("user").write(user_input)

    with st.spinner("Thinking..."):
        # ✅ यहाँ वही model डालो जो आपके project में enabled है
        model = genai.GenerativeModel("gemini-1.0-pro")  
        response = model.generate_content(user_input)
        reply = response.text

    st.session_state["messages"].append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)
