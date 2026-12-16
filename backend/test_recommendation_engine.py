import pytest
from roi_engine import calculate_roi
from scenario_engine import calculate_scenarios
from recommendation_engine import generate_recommendations


def build_recommendations(baseline, subscription, implementation):
    departments = [
        {
            "name": "Sales",
            "baseline": baseline,
            "improvement": 10
        },
        {
            "name": "Technology",
            "baseline": baseline,
            "improvement": 10
        }
    ]

    results = calculate_roi(
        departments=departments,
        subscription=subscription,
        implementation=implementation,
        ramp=2,
        realization=75
    )

    scenarios = calculate_scenarios(
        departments=departments,
        subscription=subscription,
        implementation=implementation,
        ramp=2
    )

    return generate_recommendations(results, scenarios)


def test_recommendations_return_list():
    recommendations = build_recommendations(
        1000000, 3000, 5000
    )

    assert isinstance(recommendations, list)
    assert len(recommendations) > 0


def test_positive_roi_recommendation():
    recommendations = build_recommendations(
        1000000, 3000, 5000
    )

    assert any(
        "positive ROI" in item
        for item in recommendations
    )


def test_negative_roi_recommendation():
    recommendations = build_recommendations(
        10000, 3000, 5000
    )

    assert any(
        "Review investment costs" in item
        for item in recommendations
    )


def test_department_priorities():
    recommendations = build_recommendations(
        1000000, 3000, 5000
    )

    assert any(
        "Sales" in item and "Technology" in item
        for item in recommendations
    )


def test_pilot_recommendation():
    recommendations = build_recommendations(
        1000000, 3000, 5000
    )

    assert any(
        "controlled pilot" in item
        for item in recommendations
    )


def test_zero_investment_recommendation():
    recommendations = build_recommendations(
        1000000, 0, 0
    )

    assert any(
        "ROI cannot be calculated" in item
        for item in recommendations
    )