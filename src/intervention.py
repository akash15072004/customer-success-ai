def generate_interventions(accounts):

    interventions = []

    for acc in accounts[:3]:

        interventions.append({
            "account": acc["account"],
            "plan": "Launch onboarding webinar and schedule executive review."
        })

    return interventions