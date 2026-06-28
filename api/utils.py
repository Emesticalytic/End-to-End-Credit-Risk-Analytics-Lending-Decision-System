def assign_risk_band(probability_of_default: float) -> str:
    if probability_of_default < 0.10:
        return "Low Risk"
    elif probability_of_default < 0.30:
        return "Medium Risk"
    elif probability_of_default < 0.60:
        return "High Risk"
    else:
        return "Very High Risk"


def assign_lending_decision(probability_of_default: float) -> str:
    if probability_of_default < 0.10:
        return "Approve"
    elif probability_of_default < 0.30:
        return "Standard Review"
    elif probability_of_default < 0.60:
        return "Manual Underwriting"
    else:
        return "Reject"


def assign_interest_rate(probability_of_default: float) -> float:
    if probability_of_default < 0.10:
        return 5.50
    elif probability_of_default < 0.30:
        return 7.50
    elif probability_of_default < 0.60:
        return 10.50
    else:
        return 14.50