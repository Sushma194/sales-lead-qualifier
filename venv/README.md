🚀 Next-Gen Sales Lead Qualifier

An AI-inspired lead qualification system built using FastAPI that intelligently scores and classifies sales leads into Hot, Warm, or Cold categories based on business metrics.

📌 Project Overview

Sales teams often struggle to prioritize leads efficiently.
This project solves that problem by:

Using weighted scoring logic

Calculating conversion probability

Assigning priority rank

Generating AI-style business insights

The system analyzes:

Company Size

Budget

Engagement Score

And returns:

Lead Score

Lead Status (Hot/Warm/Cold)

Priority Ranking

Conversion Probability

AI-based Explanation

🧠 Features

✅ Weighted Scoring Algorithm
✅ Lead Classification System
✅ Conversion Probability Estimation
✅ AI-style Business Insights
✅ FastAPI Backend with Swagger UI
✅ Clean Modular Code Structure

🛠 Tech Stack

Python 3.x

FastAPI

Uvicorn

Pydantic

📂 Project Structure
sales-lead-qualifier/
│
├── main.py
├── scoring_engine.py
├── insights.py
├── requirements.txt
└── README.md

⚙️ Installation & Setup
1️⃣ Clone Repository
git clone https://github.com/Sushma194/sales-lead-qualifier.git
cd sales-lead-qualifier

2️⃣ Create Virtual Environment
python -m venv venv


Activate:

Windows:

.\venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Run the Application
uvicorn main:app --reload


You should see:

Uvicorn running on http://127.0.0.1:8000

🧪 API Testing

Open in browser:

http://127.0.0.1:8000/docs


Use the /analyze-lead endpoint.

Sample Input
{
  "company_size": 300,
  "budget": 150000,
  "engagement_score": 82
}

Sample Output
{
  "lead_score": 88.4,
  "status": "🔥 HOT LEAD",
  "priority_rank": 1,
  "conversion_probability": "85-95%",
  "ai_explanation": [
    "Company has strong scaling potential.",
    "Budget indicates serious buying intent.",
    "High engagement suggests readiness to convert."
  ]
}

🏗 Architecture Flow

User sends lead data via API

Scoring engine calculates weighted score

Insight module generates business explanation

API returns structured response

🔮 Future Improvements

Machine Learning-based prediction model

CRM integration

Dashboard UI using Streamlit

Bulk CSV upload support

Database integration (PostgreSQL)

Deployment on Render / Railway

📈 Use Cases

Sales Team Lead Prioritization

CRM Automation

Marketing Funnel Optimization

Startup Lead Screening

👩‍💻 Author

Sushma Munagala
AI & Data Enthusiast