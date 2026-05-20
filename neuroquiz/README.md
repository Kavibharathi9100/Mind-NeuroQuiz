# ⚡ NeuroQuiz — AI/ML Intelligence Quiz Platform

A sleek, production-grade quiz application built with Python & Flask, featuring a cyberpunk neural aesthetic and a robust SQLite backend.

![NeuroQuiz](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-2.3+-green?style=for-the-badge&logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-3-orange?style=for-the-badge&logo=sqlite)
![License](https://img.shields.io/badge/License-MIT-purple?style=for-the-badge)

---

## 🚀 Features

- **6 Categories**: AI, Machine Learning, Deep Learning, NLP, Python, SQL & Databases
- **3 Difficulty Levels**: Easy, Medium, Hard — up to 50 stages each
- **300+ Questions** with explanations for every answer
- **SQL Database**: SQLite backend with normalized schema (categories, questions, scores)
- **Leaderboard**: Track and compare top scores across all categories
- **Instant Feedback**: Correct/incorrect indicator + explanation on every question
- **Cyberpunk UI**: Dark neural aesthetic with neon glows and smooth animations
- **Responsive**: Works on desktop, tablet, and mobile

---

## 📦 Project Structure

```
neuroquiz/
├── app.py                 # Flask application & routes
├── requirements.txt       # Dependencies
├── neuroquiz.db           # SQLite database (auto-created)
├── database/
│   ├── db.py              # DB connection & schema init
│   └── seed.py            # Question seeding logic (300+ questions)
└── templates/
    ├── base.html          # Base layout with nav & styles
    ├── index.html         # Landing page
    ├── categories.html    # Category selection
    ├── levels.html        # Difficulty level selection
    ├── quiz.html          # Interactive quiz interface
    ├── result.html        # Score results page
    └── leaderboard.html   # Top scores leaderboard
```

---

## 🛠️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/neuroquiz.git
cd neuroquiz
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the application
```bash
python app.py
```

### 5. Open in browser
```
http://localhost:5000
```

The database is **auto-created** and **auto-seeded** on first run. No setup needed!

---

## 🗄️ Database Schema

```sql
-- Categories table
CREATE TABLE categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    icon TEXT NOT NULL,
    color TEXT NOT NULL,
    description TEXT
);

-- Questions table
CREATE TABLE questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_id INTEGER NOT NULL,
    difficulty TEXT NOT NULL CHECK(difficulty IN ('easy','medium','hard')),
    question TEXT NOT NULL,
    option_a TEXT NOT NULL,
    option_b TEXT NOT NULL,
    option_c TEXT NOT NULL,
    option_d TEXT NOT NULL,
    correct_answer TEXT NOT NULL,
    explanation TEXT,
    FOREIGN KEY(category_id) REFERENCES categories(id)
);

-- Scores table
CREATE TABLE scores (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_id INTEGER NOT NULL,
    difficulty TEXT NOT NULL,
    score INTEGER NOT NULL,
    total INTEGER NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(category_id) REFERENCES categories(id)
);
```

---

## 🎮 How to Play

1. **Choose a Category** — AI, ML, DL, NLP, Python, or SQL
2. **Select Difficulty** — Easy, Medium, or Hard
3. **Answer Questions** — 4 options per question, instant feedback
4. **Review Results** — See your score, percentage, and ranking
5. **Track Progress** — Check the leaderboard for top scores

---

## 🧩 Quiz Content

| Category | Easy | Medium | Hard | Total |
|----------|------|--------|------|-------|
| Artificial Intelligence | 20 | 20 | 10 | 50 |
| Machine Learning | 20 | 20 | 10 | 50 |
| Deep Learning | 20 | 20 | 10 | 50 |
| NLP | 20 | 15 | 5 | 40 |
| Python | 20 | 15 | 5 | 40 |
| SQL & Databases | 20 | 15 | 5 | 40 |

---

## 🎨 Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.8+, Flask |
| Database | SQLite3 |
| Frontend | Jinja2 Templates, Vanilla JS |
| Fonts | Google Fonts (Orbitron, Exo 2) |
| Styling | Pure CSS with CSS Variables |

---

## 📄 License

MIT License — feel free to use, fork, and extend!

---

<p align="center">Built with ⚡ — NeuroQuiz AI/ML Quiz Platform</p>
