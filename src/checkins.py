def prepare_checkins(checkins):

    results = []

    for _, row in checkins.iterrows():

        results.append({
            "account": row.get("account_name", "Unknown"),
            "summary": "Customer usage stable.",
            "next_steps": [
                "Schedule follow-up",
                "Monitor account"
            ]
        })

    return results