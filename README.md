🧠 AI Study Planner Backend (Rule-Based System)

A stateful, conversation-driven study planner backend built using FastAPI.
The system tracks user study progress, availability, and generates weekly and daily study plans using a Pomodoro-based planning logic.

⚠️ This version is intentionally rule-based to ensure correctness, debuggability, and strong architectural foundations. LLM integration is planned as a future enhancement.

🚀 Features

✅ Stateful user memory (stored in database)

✅ Study availability tracking (hours/day, pomodoro length)

✅ Subject-wise progress tracking

✅ Weekly study plan generation

✅ Daily study plan generation

✅ Conversation-based workflow (intent detection)

✅ Default plan generation when no data is available

✅ Clean separation of services (intent, planner, memory, progress)

✅ Database-backed persistence using SQLAlchemy

app/
├── main.py
├── chat/
│   ├── chat.py          # Chat API endpoint
│   └── schemas.py       # Request schemas
├── services/
│   ├── intent.py        # Intent detection
│   ├── planner.py       # Weekly & daily plan logic
│   ├── progress_update.py
│   ├── memory.py        # User state handling
│   └── llm.py           # (Optional / future use)
├── db/
│   ├── database.py      # Engine & Session
│   ├── base.py          # Declarative Base
│   ├── models.py        # SQLAlchemy models
│   └── init_db.py       # DB initialization

Tech Stack

Backend: FastAPI

Language: Python

ORM: SQLAlchemy

Database: SQLite

Validation: Pydantic

Architecture: Service-based modular design


📌 How the System Works

User sends messages via /chat

Intent is detected (e.g. update progress, generate plan)

User state is loaded from the database

Planner logic generates weekly/daily plans

Updated state is persisted back to DB

Response is returned to the user


▶️ How to Run Locally

1️⃣ Clone the repository
git clone https://github.com/your-username/ai-study-planner-backend.git
cd ai-study-planner-backend

2️⃣ Create & activate virtual environment
python -m venv myenv
myenv\Scripts\activate   # Windows
# source myenv/bin/activate  # Linux/Mac

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Initialize database
python -c "from app.db.init_db import init_db; init_db()"

5️⃣ Run the server
uvicorn app.main:app --reload


🔌 API Endpoint
POST /chat

Request Body

{
  "user_id": 1,
  "user_name": "Gaurav",
  "message": "Generate my daily plan"
}


Response

{
  "09:00-10:30": "Operating Systems",
  "11:00-12:30": "Computer Networks"
}

🔮 Future Improvements

🔹 LLM-based reasoning for flexible planning

🔹 Authentication & user accounts

🔹 Frontend (React / Next.js)

🔹 Redis for session caching

🔹 Analytics dashboard



🎯 Why Rule-Based First?

This project prioritizes:

Correctness

Debuggability

Maintainability

Strong backend fundamentals

LLMs are planned as a layer on top, not a replacement for core logic.

👨‍💻 Author

Gaurav Choudhary
Computer Science Engineer
Backend • FastAPI • System Design