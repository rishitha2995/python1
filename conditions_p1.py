if disciplinary_case:
    if sports_quota:
        if marks >= 85 and attendance >= 75:
            result = "Special Consideration"
        else:
            result = "Disqualified"
    else:
        result = "Disqualified"

else:
    if marks >= 90:
        if attendance >= 80:
            result = "Excellent"
        else:
            result = "Academically Strong but Low Attendance"

    elif marks >= 75:
        if attendance >= 70:
            result = "Good"
        else:
            result = "Needs Improvement"

    else:
        if sports_quota and attendance >= 60:
            result = "Sports Admission"
        else:
            result = "Fail"

print(result)
