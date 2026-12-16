from roi_engine import calculate_roi


def calculate_scenarios(
    departments,
    subscription,
    implementation,
    ramp
):
    scenarios = {
        "Conservative": 50,
        "Expected": 75,
        "Optimistic": 100
    }

    scenario_results = []

    for name, realization in scenarios.items():

        result = calculate_roi(
            departments=departments,
            subscription=subscription,
            implementation=implementation,
            ramp=ramp,
            realization=realization
        )

        scenario_results.append({
            "scenario": name,
            "realization": realization,
            "total_benefit": result["total_benefit"],
            "total_investment": result["total_investment"],
            "net_benefit": result["net_benefit"],
            "roi": result["roi"],
            "payback_period": result["payback_period"]
        })

    return scenario_results