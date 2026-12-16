from roi_engine import calculate_roi
from scenario_engine import calculate_scenarios
from recommendation_engine import generate_recommendations

departments = [
    {"name": "Sales", "baseline": 2000000, "improvement": 3},
    {"name": "Marketing", "baseline": 200000, "improvement": 10},
    {"name": "Operations", "baseline": 500000, "improvement": 10},
    {"name": "Accounting", "baseline": 150000, "improvement": 10},
    {"name": "Technology", "baseline": 600000, "improvement": 10}
]

# Investment assumptions
subscription = 3000
implementation = 5000
ramp = 2
realization = 75

# Calculate financial results
roi_results = calculate_roi(
    departments,
    subscription,
    implementation,
    ramp,
    realization
)

# Calculate financial scenarios
scenarios = calculate_scenarios(
    departments,
    subscription,
    implementation,
    ramp
)

# Generate business recommendations
recommendations = generate_recommendations(
    roi_results,
    scenarios
)

# Display recommendations
print("\nEXECUTIVE BUSINESS RECOMMENDATIONS")
print("=" * 50)

for index, recommendation in enumerate(
    recommendations, start=1
):
    print(f"\n{index}. {recommendation}")