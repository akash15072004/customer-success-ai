def review_outputs(outputs):

    results = []

    for _, row in outputs.iterrows():

        text = str(row.to_dict())

        issues = []

        if len(text) < 50:
            issues.append("Too short")

        results.append({
            "issues": issues if issues else ["Passed"]
        })

    return results