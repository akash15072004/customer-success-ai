import json
import os

from src.data_loader import load_data
from src.account_review import review_accounts
from src.prioritization import prioritize
from src.ticket_handler import process_tickets
from src.checkins import prepare_checkins
from src.quality_review import review_outputs
from src.intervention import generate_interventions
from src.token_tracker import save_token_report


def main():

    # Create output folder
    os.makedirs("outputs/run_1", exist_ok=True)

    # Load data
    data = load_data()

    # Account review
    reviews = review_accounts(data["accounts"])

    # Prioritization
    prioritized = prioritize(reviews)

    # Ticket routing
    ticket_results = process_tickets(data["tickets"])

    # Check-in preparation
    checkins = prepare_checkins(data["checkins"])

    # Quality review
    quality_results = review_outputs(data["outputs"])

    # Intervention planning
    interventions = generate_interventions(prioritized)

    # Save outputs
    with open("outputs/run_1/prioritized_accounts.json", "w") as f:
        json.dump(prioritized, f, indent=2)

    with open("outputs/run_1/ticket_routes.json", "w") as f:
        json.dump(ticket_results, f, indent=2)

    with open("outputs/run_1/interventions.json", "w") as f:
        json.dump(interventions, f, indent=2)

    # Console output
    print("\\n=== PRIORITIZED ACCOUNTS ===")
    print(prioritized[:5])

    print("\\n=== TICKET ROUTING ===")
    print(ticket_results[:5])

    print("\\n=== CHECKIN PREP ===")
    print(checkins[:3])

    print("\\n=== QUALITY REVIEW ===")
    print(quality_results[:3])

    print("\\n=== INTERVENTIONS ===")
    print(interventions[:3])

    # Save token report
    save_token_report()


if __name__ == "__main__":
    main()