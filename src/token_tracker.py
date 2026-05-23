import pandas as pd

token_log = []

def log_tokens(stage, input_tokens, output_tokens, cost):

    token_log.append({
        "stage": stage,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "cost": cost
    })

def save_token_report():

    df = pd.DataFrame(token_log)

    df.to_csv(
        "outputs/token_report.csv",
        index=False
    )