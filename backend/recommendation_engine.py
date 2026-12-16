def generate_recommendations(roi_results, scenarios):

    recommendations = []

    roi = roi_results["roi"]
    net_benefit = roi_results["net_benefit"]
    payback = roi_results["payback_period"]

    # 1. Financial opportunity

    if roi is None:
        recommendations.append(
            "ROI cannot be calculated without an investment cost."
        )

    elif roi > 0:
        recommendations.append(
            f"The investment projects a positive ROI of "
            f"{roi:.2f}% and a first-year net benefit "
            f"of ${net_benefit:,.2f}."
        )

    else:
        recommendations.append(
            "Review investment costs and improvement "
            "assumptions before proceeding."
        )

    # 2. Payback assessment

    if payback is not None:
        recommendations.append(
            f"The estimated payback period is "
            f"{payback:.2f} months."
        )

    else:
        recommendations.append(
            "Payback is not projected under the current assumptions."
        )

    # 3. Department prioritization

    departments = roi_results["departments"]

    ranked_departments = sorted(
        departments,
        key=lambda department: department["first_year_benefit"],
        reverse=True
    )

    priority_departments = [
        department["name"]
        for department in ranked_departments
        if department["first_year_benefit"] > 0
    ][:2]

    if priority_departments:
        recommendations.append(
            f"Consider prioritizing a pilot in "
            f"{' and '.join(priority_departments)} "
            f"based on projected financial benefits."
        )

    # 4. Financial risk assessment

    for scenario in scenarios:

        if scenario["scenario"] == "Conservative":

            conservative_roi = scenario["roi"]

            if conservative_roi is None:
                recommendations.append(
                    "Conservative scenario ROI is unavailable."
                )

            elif conservative_roi > 0:
                recommendations.append(
                    f"The conservative scenario projects "
                    f"a positive ROI of {conservative_roi:.2f}%."
                )

            else:
                recommendations.append(
                    "The conservative scenario indicates "
                    "financial risk. Review assumptions "
                    "before committing to the investment."
                )

    # 5. Business implementation recommendation

    recommendations.append(
        "Validate financial assumptions through a controlled "
        "pilot before expanding across the organization."
    )

    return recommendations