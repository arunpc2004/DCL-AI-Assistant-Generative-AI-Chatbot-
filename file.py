from groq import Groq
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

client=Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(
    page_title = "DCL AI ASSISTANT",
    layout = "wide"
)
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

#sidebar

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": "You are a generic AI. Your name is VIVA.",
        }
    ]
    # st.rerun()

  
with st.sidebar:
    st.title("DCL AI ASSISTANT")
    model=st.selectbox(
        "choose any model",
        [
            "llama-3.3-70b-versatile",
            "llama-3.3-8b-instant",
        ]
    )

    if st.button("+ New Chat"):
        st.session_state.messages = [
            {
                "role": "system",
                "content": "You are a generic AI. Your name is VIVA.",
            }
        ]
    st.subheader("recent chats")
    for chat in reversed(st.session_state.chat_history[-10:]):
        st.write(f"{chat}")
        

for message in st.session_state.messages:
    if message["role"]=="user":
        with st.chat_message("user"):
            st.write(message["content"])
    elif message["role"]=="assistant":
        with st.chat_message("assistant"):
            st.write(message["content"])

prompt = st.chat_input("Text With AI Assistant")

# user_prompt = st.text_area(
#     " Enter Your prompt here !:",
#     placeholder = "Ask me Anything !!"
# )

if prompt:
    st.session_state.chat_history.append(
        prompt[:50]
    )

    st.session_state.messages.append(
        {
            "role":"user",
            "content":prompt
        }
    )
    # if the prompt is from user accept the prompt and write it to LLM
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        anw=""
        
        stream = client.chat.completions.create(
            model = model,
            messages = st.session_state.messages,
            stream=True
        )
        for chunk in stream:
            if chunk.choices[0].delta.content:
                token=chunk.choices[0].delta.content
                anw=anw+token
                response_placeholder.write(anw)

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content": anw
        }
    )