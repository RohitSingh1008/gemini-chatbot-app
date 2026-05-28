import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="Gemini Chatbot", layout="wide")

# Custom CSS/JS load
with open("static/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

with open("static/script.js") as f:
    st.markdown(f"<script>{f.read()}</script>", unsafe_allow_html=True)

st.title("🤖 Gemini Chatbot")

api_key = st.text_input("AIzaSyD2PRFjUSDXM5u67-zI31-PiIjjuNQp4Yc", type="password")

if api_key:
    genai.configure(api_key=api_key)

    if "messages" not in st.session_state:
        st.session_state["messages"] = []

    for msg in st.session_state["messages"]:
        if msg["role"] == "user":
            st.chat_message("user").write(msg["content"])
        else:
            st.chat_message("assistant").write(msg["content"])

    user_input = st.chat_input("Type your message...")
    if user_input:
        st.session_state["messages"].append({"role": "user", "content": user_input})
        st.chat_message("user").write(user_input)

        with st.spinner("Thinking..."):
            model = genai.GenerativeModel("gemini-1.5-flash")
            response = model.generate_content(user_input)
            reply = response.text

        st.session_state["messages"].append({"role": "assistant", "content": reply})
        st.chat_message("assistant").write(reply)

        # Text-to-Speech (JS trigger)
        st.markdown(f"<script>readText(`{reply}`)</script>", unsafe_allow_html=True)
