def process_tickets(tickets):

    results = []

    for _, ticket in tickets.iterrows():

        severity = str(ticket.get("severity", "low")).lower()

        if severity == "critical":
            route = "ESCALATE"

        elif severity == "high":
            route = "IMMEDIATE_RESPONSE"

        elif severity == "medium":
            route = "FOLLOW_UP"

        else:
            route = "RESOLVE"

        results.append({
            "ticket_id": ticket.get("ticket_id", "N/A"),
            "severity": severity,
            "route": route
        })

    return results