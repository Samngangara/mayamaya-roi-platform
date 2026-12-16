import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


@pytest.fixture
def payload():
    return {
        "departments": [
            {"name": "Sales", "baseline": 2000000, "improvement": 3},
            {"name": "Marketing", "baseline": 200000, "improvement": 10},
            {"name": "Operations", "baseline": 500000, "improvement": 10},
            {"name": "Accounting", "baseline": 150000, "improvement": 10},
            {"name": "Technology", "baseline": 600000, "improvement": 10}
        ],
        "subscription": 3000,
        "implementation": 5000,
        "ramp": 2,
        "realization": 75
    }


def test_home_endpoint():
    response = client.get("/")
    assert response.status_code == 200


def test_roi_endpoint(payload):
    response = client.post(
        "/api/calculate-roi",
        json=payload
    )

    assert response.status_code == 200
    assert response.json()["roi"] == pytest.approx(212.5)


def test_scenario_endpoint(payload):
    payload.pop("realization")

    response = client.post(
        "/api/calculate-scenarios",
        json=payload
    )

    assert response.status_code == 200
    assert len(response.json()["scenarios"]) == 3


def test_recommendation_endpoint(payload):
    response = client.post(
        "/api/recommendations",
        json=payload
    )

    assert response.status_code == 200
    assert len(response.json()["recommendations"]) > 0


def test_negative_subscription(payload):
    payload["subscription"] = -3000

    response = client.post(
        "/api/calculate-roi",
        json=payload
    )

    assert response.status_code == 422


def test_invalid_realization(payload):
    payload["realization"] = 150

    response = client.post(
        "/api/calculate-roi",
        json=payload
    )

    assert response.status_code == 422


def test_invalid_ramp(payload):
    payload["ramp"] = 15

    response = client.post(
        "/api/calculate-roi",
        json=payload
    )

    assert response.status_code == 422


def test_empty_departments(payload):
    payload["departments"] = []

    response = client.post(
        "/api/calculate-roi",
        json=payload
    )

    assert response.status_code == 422

def test_ai_success(payload, monkeypatch):
    def mock_ai(*args, **kwargs):
        return "Projected ROI is 212.50%."

    monkeypatch.setattr(
        "main.generate_ai_insights",
        mock_ai
    )

    response = client.post(
        "/api/ai-insights",
        json=payload
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "success"
    assert data["source"] == "openai"
    assert "212.50%" in data["insights"]


def test_ai_service_failure(payload, monkeypatch):
    from openai import OpenAIError

    def mock_failure(*args, **kwargs):
        raise OpenAIError("Simulated AI service failure")

    monkeypatch.setattr(
        "main.generate_ai_insights",
        mock_failure
    )

    response = client.post(
        "/api/ai-insights",
        json=payload
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "fallback"
    assert data["source"] == "rule-based"
    assert len(data["insights"]) > 0


def test_empty_ai_response(payload, monkeypatch):
    monkeypatch.setattr(
        "main.generate_ai_insights",
        lambda *args, **kwargs: ""
    )

    response = client.post(
        "/api/ai-insights",
        json=payload
    )

    assert response.status_code == 200
    assert response.json()["source"] == "rule-based"


def test_ai_financial_context(payload, monkeypatch):
    def mock_ai(roi_results, scenarios, recommendations):
        first_year_total = sum(
            item["first_year_benefit"]
            for item in roi_results["departments"]
        )

        annual_total = sum(
            item["annual_benefit"]
            for item in roi_results["departments"]
        )

        assert first_year_total == pytest.approx(128125)
        assert annual_total == pytest.approx(153750)

        assert first_year_total == pytest.approx(
            roi_results["total_benefit"]
        )

        assert annual_total == pytest.approx(
            roi_results["annual_run_rate"]
        )

        return "Financial context validated."

    monkeypatch.setattr(
        "main.generate_ai_insights",
        mock_ai
    )

    response = client.post(
        "/api/ai-insights",
        json=payload
    )

    assert response.status_code == 200
    assert response.json()["source"] == "openai"