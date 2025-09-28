import time
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/chat"

st.set_page_config(page_title="Ollama Chatbot", page_icon="🤖", layout="centered")

st.title("🤖 Ollama Chatbot")

if "history" not in st.session_state:
    st.session_state["history"] = []

user_input = st.text_input("You:", placeholder="Type your message here...")

if st.button("Send") and user_input:
    with st.spinner("Generating response..."):
        try:
            response = requests.post(API_URL, json={"text": user_input})
            bot_reply_full = response.json().get("reply", "Error")
        except Exception as e:
            bot_reply_full = f"Error: {e}"

        # Simulate streaming by printing incrementally
        bot_reply_stream = ""
        message_placeholder = st.empty()
        for char in bot_reply_full:
            bot_reply_stream += char
            message_placeholder.markdown(f"**🤖 Bot:** {bot_reply_stream}")
            time.sleep(0.02)  # small delay to simulate typing

        st.session_state["history"].append(("Bot", bot_reply_full))
        st.rerun()


# Display chat history
for sender, message in st.session_state["history"]:
    if sender == "You":
        st.markdown(f"**🧑 {sender}:** {message}")
    else:
        st.markdown(f"**🤖 {sender}:** {message}")
