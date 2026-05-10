# Persona Chatbot 🤖

AI-powered multi-personality chatbot built using LangChain and Mistral AI. The chatbot supports different assistant personalities like funny, angry, teacher, and pirate, along with conversation memory and chat history saving.

---

## 🚀 Features

* Multiple AI personalities (Funny, Angry, Teacher, Pirate)
* Conversation memory (context-aware chat)
* Chat history persistence
* Powered by LangChain + Mistral AI
* Terminal-based interactive chatbot

---

## 🛠️ Tech Stack

* Python
* LangChain
* Mistral AI
* dotenv

---

## 📦 Installation

```bash
git clone https://github.com/your-username/persona-chatbot.git
cd persona-chatbot
pip install -r requirements.txt
```

---

## 🔐 Setup Environment Variables

Create a `.env` file:

```env
MISTRAL_API_KEY=your_api_key_here
```

---

## ▶️ Run the Project

```bash
python main.py
```

---

## 💡 How it Works

1. User selects an assistant personality
2. Chat starts in terminal
3. Messages are stored in memory
4. AI responds using selected personality context

---

## 📁 Project Structure

```
persona-chatbot/
│── main.py
│── .env
│── .gitignore
│── requirements.txt
│── chat_history.json
```

---

## 📌 Future Improvements

* Streamlit UI
* Vector memory (RAG-based memory)
* Voice assistant integration
* Web-based frontend

---

## 👨‍💻 Author

Built as a learning project for understanding GenAI, LangChain, and LLM-based application design.
