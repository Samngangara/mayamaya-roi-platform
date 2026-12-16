import pytest
from roi_engine import calculate_roi


@pytest.fixture
def roi_results():
    departments = [
        {"name": "Sales", "baseline": 2000000, "improvement": 3},
        {"name": "Marketing", "baseline": 200000, "improvement": 10},
        {"name": "Operations", "baseline": 500000, "improvement": 10},
        {"name": "Accounting", "baseline": 150000, "improvement": 10},
        {"name": "Technology", "baseline": 600000, "improvement": 10}
    ]

    return calculate_roi(
        departments=departments,
        subscription=3000,
        implementation=5000,
        ramp=2,
        realization=75
    )


def test_total_benefit(roi_results):
    assert roi_results["total_benefit"] == pytest.approx(128125)


def test_total_investment(roi_results):
    assert roi_results["total_investment"] == pytest.approx(41000)


def test_net_benefit(roi_results):
    assert roi_results["net_benefit"] == pytest.approx(87125)


def test_roi_percentage(roi_results):
    assert roi_results["roi"] == pytest.approx(212.5)


def test_annual_run_rate(roi_results):
    assert roi_results["annual_run_rate"] == pytest.approx(153750)


def test_payback_period(roi_results):
    assert roi_results["payback_period"] == pytest.approx(
        3.121019, abs=0.001
    )


def test_benefit_cost_ratio(roi_results):
    assert roi_results["benefit_cost_ratio"] == pytest.approx(3.125)


def test_department_reconciliation(roi_results):
    department_total = sum(
        department["first_year_benefit"]
        for department in roi_results["departments"]
    )

    assert department_total == pytest.approx(
        roi_results["total_benefit"]
    )


def test_zero_investment():
    result = calculate_roi(
        departments=[
            {"name": "Sales", "baseline": 100000, "improvement": 10}
        ],
        subscription=0,
        implementation=0,
        ramp=0,
        realization=100
    )

    assert result["roi"] is None
    assert result["total_investment"] == 0
    assert result["net_benefit"] == 10000
    assert result["benefit_cost_ratio"] is None


def test_negative_roi():
    result = calculate_roi(
        departments=[
            {"name": "Sales", "baseline": 100000, "improvement": 1}
        ],
        subscription=3000,
        implementation=5000,
        ramp=0,
        realization=100
    )

    assert result["roi"] < 0
    assert result["net_benefit"] == -40000
    assert result["payback_period"] is None


def test_zero_improvement():
    result = calculate_roi(
        departments=[
            {"name": "Sales", "baseline": 100000, "improvement": 0}
        ],
        subscription=1000,
        implementation=5000,
        ramp=0,
        realization=100
    )

    assert result["total_benefit"] == 0
    assert result["roi"] == pytest.approx(-100)
    assert result["payback_period"] is None


def test_full_year_ramp():
    result = calculate_roi(
        departments=[
            {"name": "Sales", "baseline": 100000, "improvement": 10}
        ],
        subscription=1000,
        implementation=5000,
        ramp=12,
        realization=100
    )

    assert result["total_benefit"] == 0
    assert result["annual_run_rate"] == 10000
    assert result["roi"] == pytest.approx(-100)


def test_zero_realization():
    result = calculate_roi(
        departments=[
            {"name": "Sales", "baseline": 100000, "improvement": 10}
        ],
        subscription=1000,
        implementation=5000,
        ramp=0,
        realization=0
    )

    assert result["total_benefit"] == 0
    assert result["annual_run_rate"] == 0
    assert result["roi"] == pytest.approx(-100)