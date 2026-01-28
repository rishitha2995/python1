if criminal_record:
    result = "Rejected"
else:
    if salary >= 50000:
        if credit_score >= 750:
            if 21 <= age <= 60:
                result = "Approved"
            else:
                result = "Age Restriction"
        elif credit_score >= 650:
            if not existing_loans:
                result = "Approved with Higher Interest"
            else:
                result = "Further Review"
        else:
            result = "Low Credit Score"
    else:
        if credit_score >= 700 and not existing_loans:
            if age >= 25:
                result = "Approved (Low Income Exception)"
            else:
                result = "Rejected"
        else:
            result = "Rejected"
print(result)
