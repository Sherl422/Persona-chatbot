from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import json

from langchain.chat_models import init_chat_model
from langchain.messages import AIMessage, HumanMessage, SystemMessage


# Chat Model
llm = init_chat_model(
    model="mistral-small-latest",
    temperature=0,
    max_retries=2
)


# Assistant Personalities
personality_selector = {
    "Funny Assistant": SystemMessage(content="You are a Funny Assistant"),
    "Angry Assistant": SystemMessage(content="You are a Angry Assistant"),
    "Teacher Assistant": SystemMessage(content="You are a Teacher Assistant"),
    "Pirate Assistant": SystemMessage(content="You are a Pirate Assistant")
}


# Streamlit UI
st.title("Mistral Chat Assistant")

selected_personality = st.selectbox(
    "Choose Assistant Personality",
    list(personality_selector.keys())
)


# Session State
if "messages" not in st.session_state:
    st.session_state.messages = [
        personality_selector[selected_personality]
    ]

if "current_personality" not in st.session_state:
    st.session_state.current_personality = selected_personality


# Reset messages if personality changes
if st.session_state.current_personality != selected_personality:
    st.session_state.messages = [
        personality_selector[selected_personality]
    ]
    st.session_state.current_personality = selected_personality


# Display Chat History
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)

    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.write(msg.content)


# User Input
prompt = st.chat_input("Type your message...")

if prompt:

    # Add Human Message
    st.session_state.messages.append(HumanMessage(content=prompt))

    with st.chat_message("user"):
        st.write(prompt)

    # Get AI Response
    response = llm.invoke(st.session_state.messages)

    # Add AI Message
    st.session_state.messages.append(
        AIMessage(content=response.content)
    )

    with st.chat_message("assistant"):
        st.write(response.content)

    # Keep Last 10 Messages
    st.session_state.messages = st.session_state.messages[-10:]


# Save Chat History Button
if st.button("Save Chat History"):

    # Save TXT
    with open("chat_history.txt", "w", encoding="utf-8") as file:
        for msg in st.session_state.messages:
            file.write(msg.content + "\n")

    # Save JSON
    chat_h = []

    for msg in st.session_state.messages:
        chat_h.append(
            {
                "Type": type(msg).__name__,
                "Message": msg.content
            }
        )

    with open("chat_history.json", "w", encoding="utf-8") as file:
        json.dump(chat_h, file, indent=4, ensure_ascii=False)

    st.success("Chat history saved successfully!")