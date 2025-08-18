# app.py

import streamlit as st
import requests
import uuid
import time

# Page config
st.set_page_config(page_title="Cohere Chatbot", page_icon="💬", layout="centered")

# Title
st.markdown("<h1 style='text-align: center;'>Farida Ehab Chatbot</h1>", unsafe_allow_html=True)

# Session ID
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

# Messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
if prompt := st.chat_input("What is on your mind?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Bot thinking
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        message_placeholder.markdown("Thinking...")

        try:
            response = requests.post(
                "http://127.0.0.1:8000/chat",
                json={"message": prompt}
            )
            if response.status_code == 200:
                answer = response.json()["response"]
                source = response.json()["source"]
            else:
                answer = "❌ Error from API"
                source = "Unknown"
        except Exception as e:
            answer = f"⚠️ Could not connect to API: {e}"
            source = "Unknown"

        # Typing effect
        final_text = ""
        for char in answer:
            final_text += char
            message_placeholder.markdown(final_text + f"\n*Source: {source}*")
            time.sleep(0.02)  # speed of typing effect

    # Save bot response
    st.session_state.messages.append({"role": "assistant", "content": answer})
