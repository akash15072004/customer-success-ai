def prioritize(reviews):
    return sorted(
        reviews,
        key=lambda x: x["risk_score"],
        reverse=True
    )