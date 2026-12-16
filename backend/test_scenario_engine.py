import pytest
from scenario_engine import calculate_scenarios


@pytest.fixture
def scenarios():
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

    return {
        item["scenario"]: item
        for item in results
    }


def test_scenario_count(scenarios):
    assert len(scenarios) == 3


def test_conservative_scenario(scenarios):
    result = scenarios["Conservative"]

    assert result["realization"] == 50
    assert result["roi"] == pytest.approx(108.333333)
    assert result["net_benefit"] == pytest.approx(
        44416.666667
    )


def test_expected_scenario(scenarios):
    result = scenarios["Expected"]

    assert result["realization"] == 75
    assert result["roi"] == pytest.approx(212.5)
    assert result["net_benefit"] == pytest.approx(87125)


def test_optimistic_scenario(scenarios):
    result = scenarios["Optimistic"]

    assert result["realization"] == 100
    assert result["roi"] == pytest.approx(316.666667)
    assert result["net_benefit"] == pytest.approx(
        129833.333333
    )


def test_scenario_roi_order(scenarios):
    assert (
        scenarios["Conservative"]["roi"]
        < scenarios["Expected"]["roi"]
        < scenarios["Optimistic"]["roi"]
    )


def test_scenario_investment_consistency(scenarios):
    for result in scenarios.values():
        assert result["total_investment"] == pytest.approx(
            41000
        )