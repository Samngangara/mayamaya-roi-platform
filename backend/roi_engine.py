def calculate_roi(
    departments,
    subscription,
    implementation,
    ramp,
    realization
):
    department_results = []

    for department in departments:

        annual_benefit = (
            department["baseline"]
            * department["improvement"]
            / 100
        )

        realized_benefit = (
            annual_benefit * realization / 100
        )

        first_year_benefit = (
            realized_benefit * (12 - ramp) / 12
        )

        department_results.append({
            "name": department["name"],
            "annual_benefit": realized_benefit,
            "first_year_benefit": first_year_benefit
        })

    total_benefit = sum(
        d["first_year_benefit"]
        for d in department_results
    )

    total_investment = subscription * 12 + implementation

    net_benefit = total_benefit - total_investment

    roi = (
        net_benefit / total_investment * 100
        if total_investment > 0
        else None
    )

    annual_run_rate = sum(
        d["annual_benefit"]
        for d in department_results
    )

    monthly_benefit = annual_run_rate / 12

    monthly_net_benefit = monthly_benefit - subscription

    benefit_cost_ratio = (
        total_benefit / total_investment
        if total_investment > 0
        else None
    )

    if total_investment == 0:
        payback_period = 0

    elif monthly_net_benefit > 0:
        payback_period = (
            ramp
            + (implementation + subscription * ramp)
            / monthly_net_benefit
        )

    else:
        payback_period = None

    return {
        "departments": department_results,
        "total_benefit": total_benefit,
        "total_investment": total_investment,
        "net_benefit": net_benefit,
        "roi": roi,
        "annual_run_rate": annual_run_rate,
        "monthly_benefit": monthly_benefit,
        "monthly_net_benefit": monthly_net_benefit,
        "benefit_cost_ratio": benefit_cost_ratio,
        "payback_period": payback_period
    }


if __name__ == "__main__":

    departments = [
        {
            "name": "Sales",
            "baseline": 2000000,
            "improvement": 3
        },
        {
            "name": "Marketing",
            "baseline": 200000,
            "improvement": 10
        },
        {
            "name": "Operations",
            "baseline": 500000,
            "improvement": 10
        },
        {
            "name": "Accounting",
            "baseline": 150000,
            "improvement": 10
        },
        {
            "name": "Technology",
            "baseline": 600000,
            "improvement": 10
        }
    ]

    result = calculate_roi(
        departments,
        subscription=3000,
        implementation=5000,
        ramp=2,
        realization=75
    )

    print(f"Total benefit: ${result['total_benefit']:,.2f}")
    print(f"Total investment: ${result['total_investment']:,.2f}")
    print(f"Net benefit: ${result['net_benefit']:,.2f}")
    print(f"ROI: {result['roi']:.2f}%")
    print(f"Annual run rate: ${result['annual_run_rate']:,.2f}")
    print(f"Monthly benefit: ${result['monthly_benefit']:,.2f}")
    print(f"Monthly net benefit: ${result['monthly_net_benefit']:,.2f}")
    print(f"Benefit-to-cost ratio: {result['benefit_cost_ratio']:.2f}x")
    print(f"Payback period: {result['payback_period']:.2f} months")