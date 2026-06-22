from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message":
        "Find the Right Specialist Backend is Running!"
    }

@app.get("/recommend")
def recommend(
    itchy: str,
    painful: str,
    swelling: str,
    spreading: str,
    bleeding: str,
    duration: str
):

    score = 0

    if itchy == "yes":
        score += 1

    if painful == "yes":
        score += 2

    if swelling == "yes":
        score += 2

    if spreading == "yes":
        score += 2

    if bleeding == "yes":
        score += 3

    if duration == "months":
        score += 1

    if bleeding == "yes":
        specialist = "Urgent Care Specialist"

    elif swelling == "yes" and painful == "yes":
        specialist = "Dermatologist"

    elif itchy == "yes" and spreading == "yes":
        specialist = "Dermatologist"

    elif duration == "months":
        specialist = "Skin Specialist"

    elif score <= 2:
        specialist = "Primary Care Physician"

    elif score <= 5:
        specialist = "Dermatologist"

    else:
        specialist = "Urgent Care Specialist"

    return {
        "score": score,
        "recommendation": specialist
    }
    @app.get("/login")
def login(username: str, password: str):

    if username == "admin" and password == "1234":
        return {"success": True}
    else:
        return {"success": False}