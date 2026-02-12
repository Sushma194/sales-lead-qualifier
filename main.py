from fastapi import FastAPI
from pydantic import BaseModel
from scoring_engine import calculate_score
from insights import generate_insights

app = FastAPI(title="Next-Gen Sales Lead Qualifier")

class Lead(BaseModel):
    company_size: int
    budget: int
    engagement_score: int

@app.get("/")
def home():
    return {
        "message": "🚀 Next-Gen Sales Lead Qualifier is Live",
        "version": "2.0"
    }

@app.post("/analyze-lead")
def analyze_lead(lead: Lead):

    score = calculate_score(lead)
    insights = generate_insights(lead, score)

    return {
        "lead_score": score,
        **insights
    }
