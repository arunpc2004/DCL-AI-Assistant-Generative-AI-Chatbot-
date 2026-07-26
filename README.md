# DCL AI Assistant - Streamlit Chatbot

A conversational AI chatbot built with Streamlit and Groq, featuring a chat interface with model selection and session history.

## What It Does

Provides a web-based chat UI where users can converse with an AI assistant named **VIVA**. Supports multiple Groq LLM models, streaming responses, and maintains chat history within the session.

## Features

- Real-time streaming responses
- Model selection from the sidebar
- Session-based chat history (last 10 chats shown in sidebar)
- New Chat button to reset the conversation
- Powered by Groq's fast inference API

## Tech Stack

- Python
- [Streamlit](https://streamlit.io/) — Web UI framework
- [Groq](https://groq.com/) — LLM API with streaming support
- `python-dotenv` — Environment variable management

## Available Models

- `llama-3.3-70b-versatile`
- `llama-3.3-8b-instant`

## Project Structure

```
genai/
├── file.py              # Main Streamlit chatbot app
├── .env                 # API keys (not committed)
└── .streamlit/
    └── config.toml      # Streamlit configuration
```

## Setup

1. Install dependencies:
   ```bash
   pip install streamlit groq python-dotenv
   ```

2. Create a `.env` file:
   ```
   GROQ_API_KEY=<your_groq_api_key>
   ```

3. Run the app:
   ```bash
   streamlit run file.py
   ```

4. Open your browser at `http://localhost:8501`

## Usage

- Type your message in the chat input at the bottom
- Select a model from the sidebar dropdown
- Click **+ New Chat** to start a fresh conversation
- Recent prompts are listed in the sidebar for reference
