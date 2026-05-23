import pandas as pd

def load_data():
    return {
        "accounts": pd.read_csv("data/accounts.csv"),
        "usage": pd.read_csv("data/usage_events.csv"),
        "tickets": pd.read_csv("data/support_tickets.csv"),
        "calls": pd.read_csv("data/call_notes.csv"),
        "checkins": pd.read_csv("data/scheduled_checkins.csv"),
        "outputs": pd.read_csv("data/junior_outputs.csv"),
        "standards": pd.read_csv("data/quality_standards.csv")
    }