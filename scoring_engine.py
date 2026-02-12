def calculate_score(lead):
    """
    Advanced weighted scoring model
    """

    weights = {
        "company_size": 0.3,
        "budget": 0.4,
        "engagement_score": 0.3
    }

    normalized_company = min(lead.company_size / 500, 1)
    normalized_budget = min(lead.budget / 200000, 1)
    normalized_engagement = min(lead.engagement_score / 100, 1)

    weighted_score = (
        normalized_company * weights["company_size"] +
        normalized_budget * weights["budget"] +
        normalized_engagement * weights["engagement_score"]
    ) * 100

    return round(weighted_score, 2)
