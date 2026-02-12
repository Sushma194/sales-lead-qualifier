def generate_insights(lead, score):

    explanation = []

    if lead.company_size > 150:
        explanation.append("Company has strong scaling potential.")
    else:
        explanation.append("Company size is moderate.")

    if lead.budget > 80000:
        explanation.append("Budget indicates serious buying intent.")
    else:
        explanation.append("Budget needs nurturing strategy.")

    if lead.engagement_score > 70:
        explanation.append("High engagement suggests readiness to convert.")
    else:
        explanation.append("Engagement improvement required.")

    # Status logic
    if score >= 75:
        status = "🔥 HOT LEAD"
        priority = 1
        probability = "85-95%"
    elif score >= 50:
        status = "⚡ WARM LEAD"
        priority = 2
        probability = "50-75%"
    else:
        status = "❄ COLD LEAD"
        priority = 3
        probability = "10-40%"

    return {
        "status": status,
        "priority_rank": priority,
        "conversion_probability": probability,
        "ai_explanation": explanation
    }
