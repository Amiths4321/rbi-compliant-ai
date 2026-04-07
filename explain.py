def explain_decision(income, credit, loan):

    if income < loan:
        return "Low income compared to loan amount"

    if credit < 600:
        return "Low credit score"

    return "Good financial profile"