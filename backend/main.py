import random
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

TOPICS = {
    "Physics HL": ["Mechanics", "Thermodynamics", "Fields", "Quantum", "Nuclear"],
    "Math HL": ["Calculus", "Algebra", "Statistics", "Geometry", "Number Theory"],
    "Chemistry HL": ["Stoichiometry", "Bonding", "Organic", "Kinetics", "Equilibrium"],
    "Biology HL": ["Cell", "Genetics", "Ecology", "Evolution", "Physiology"],
    "English A": ["Analysis", "Essay Writing", "Commentary", "Literature"],
}

QUESTIONS = [
    {"question": "What is the SI unit of force?", "options": ["Newton", "Joule", "Watt", "Pascal"], "correct_index": 0},
    {"question": "What is the derivative of x²?", "options": ["x", "2x", "2", "x²"], "correct_index": 1},
    {"question": "What is the pH of pure water?", "options": ["5", "6", "7", "8"], "correct_index": 2},
    {"question": "Which organelle is the powerhouse of the cell?", "options": ["Nucleus", "Ribosome", "Mitochondria", "Golgi"], "correct_index": 2},
    {"question": "What does 'IB' stand for?", "options": ["International Baccalaureate", "Internet Browser", "Integrated Board", "None"], "correct_index": 0},
]

@app.get("/quiz")
async def get_quiz(subject: str = "Physics HL", topic: str = "Mechanics", difficulty: str = "medium"):
    return {"questions": random.sample(QUESTIONS, min(5, len(QUESTIONS)))}

@app.get("/flashcards")
async def get_flashcards(subject: str = "Physics HL", topic: str = "Mechanics", count: int = 5):
    return {"cards": [{"front": f"{topic} concept {i+1}", "back": f"Definition for {topic} concept {i+1}"} for i in range(count)]}

@app.post("/weak-topics")
async def weak_topics(data: dict):
    scores = data.get("scores", {})
    ranked = sorted(scores.items(), key=lambda x: x[1]) if scores else [("No data", 0)]
    return {"weakest": [{"topic": t, "score": s} for t, s in ranked[:5]]}

@app.post("/daily-plan")
async def daily_plan(data: dict):
    hours = data.get("hours", 4)
    weak = data.get("weak_topics", ["Study"])
    subjects = weak[:hours] if weak else [f"Session {i+1}" for i in range(hours)]
    plan = []
    for i, s in enumerate(subjects):
        h = 9 + i
        plan.append(f"{h}:00-{h+1}:00: {s}")
    return {"schedule": plan}

@app.get("/progress")
async def get_progress():
    return {"data": [{"date": "2026-06-29", "score": 70}, {"date": "2026-06-30", "score": 75}, {"date": "2026-07-01", "score": 82}, {"date": "2026-07-02", "score": 79}, {"date": "2026-07-03", "score": 88}, {"date": "2026-07-04", "score": 85}, {"date": "2026-07-05", "score": 90}]}

@app.post("/revision-planner")
async def revision_planner(data: dict):
    exams = data.get("exams", ["Physics HL", "Math HL"])
    return {"plan": [{"subject": e, "date": "2026-08-15", "topics": TOPICS.get(e, [])} for e in exams]}
