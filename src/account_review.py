# from src.llm import ask_llm

def review_accounts(accounts):

    reviews = []

    for _, row in accounts.iterrows():

        account = row.get("account_name", "Unknown")

        risk = 40

        prompt = f"""
        Analyze this SaaS customer account.

        Account Name: {account}
        Risk Score: {risk}

        Provide:
        - churn analysis
        - expansion opportunity
        - recommended next action
        """

        ai_summary = "AI-generated account analysis placeholder"

        reviews.append({
            "account": account,
            "risk_score": risk,
            "ai_summary": ai_summary
        })

    return reviews