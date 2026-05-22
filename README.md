# 🐾 Pet Name Generator

A small **LangChain + Streamlit** app powered by **Google Gemini** that suggests creative names for your pet based on its type and color. Also includes a bonus **Wikipedia + Math agent** built on LangChain's classic agent API.

---

## ✨ Features

- **Pet Name Generator UI** — pick a pet type (dog, cat, cow, rabbit), enter a color, and Gemini suggests five cool names.
- **LangChain Agent** — a ReAct agent that can search Wikipedia and do math (e.g. *"What is the average age of a dog? Multiply the age by 3."*).
- Uses the modern LangChain runnable-pipe syntax (`prompt | llm`) plus the classic `initialize_agent` API.

---

## 🧱 Tech Stack

| Layer | Library |
|---|---|
| UI | [Streamlit](https://streamlit.io) |
| LLM | Google Gemini (`gemini-2.5-flash`) via `langchain-google-genai` |
| Orchestration | `langchain-core`, `langchain-community`, `langchain-classic` |
| Tools | Wikipedia, `llm-math` |
| Config | `python-dotenv` |

---

## 📁 Project Structure

```
langchain/
├── main.py                 # Streamlit UI for the pet name generator
├── langchain_helper.py     # LLM chain + Wikipedia/Math agent
├── requirements.txt        # Python dependencies
├── .env.example            # Template for environment variables
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

### 2. Create & activate a virtual environment

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your Google API key
Copy the example env file and fill in your key:
```bash
cp .env.example .env
```
Then edit `.env`:
```
Google_API_KEY="your-google-api-key-here"
```
Get a free key from [Google AI Studio](https://aistudio.google.com/app/apikey).

---

## ▶️ Running the App

### Run the Streamlit UI
```bash
streamlit run main.py
```
Then open the URL shown in your terminal (usually http://localhost:8501).

### Run the Wikipedia + Math agent
```bash
python langchain_helper.py
```

---

## 🧠 How It Works

**`generate_pet_name(animal_type, pet_color)`**
Builds a `PromptTemplate`, pipes it into Gemini via the LCEL `|` operator, and returns the model's suggestions.

**`langchain_agent()`**
Loads the `wikipedia` and `llm-math` tools, wraps them in a `ZERO_SHOT_REACT_DESCRIPTION` agent, and lets Gemini reason through multi-step questions.

---

## 🔒 Security

- **Never commit `.env`** — it's already in `.gitignore`.
- If you accidentally push your API key, **rotate it immediately** in Google AI Studio.

---

## 📜 License

MIT — feel free to use and modify.
