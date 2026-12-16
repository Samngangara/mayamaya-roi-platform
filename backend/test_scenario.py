from scenario_engine import calculate_scenarios

departments = [
    {"name": "Sales", "baseline": 2000000, "improvement": 3},
    {"name": "Marketing", "baseline": 200000, "improvement": 10},
    {"name": "Operations", "baseline": 500000, "improvement": 10},
    {"name": "Accounting", "baseline": 150000, "improvement": 10},
    {"name": "Technology", "baseline": 600000, "improvement": 10}
]

results = calculate_scenarios(
    departments=departments,
    subscription=3000,
    implementation=5000,
    ramp=2
)

for scenario in results:

    print("\n" + scenario["scenario"])
    print("-" * 35)

    print(f"Realization: {scenario['realization']}%")
    print(f"Total benefit: ${scenario['total_benefit']:,.2f}")
    print(f"Net benefit: ${scenario['net_benefit']:,.2f}")
    print(f"ROI: {scenario['roi']:.2f}%")
    print(f"Payback: {scenario['payback_period']:.2f} months")