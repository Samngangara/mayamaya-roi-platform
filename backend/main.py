from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from roi_engine import calculate_roi
from scenario_engine import calculate_scenarios
from recommendation_engine import generate_recommendations
from ai_engine import generate_ai_insights
from openai import OpenAIError


app = FastAPI(
    title="MayaMaya ROI Intelligence API",
    description="Workforce financial assessment engine",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"]
)


class Department(BaseModel):
    name: str = Field(min_length=1)
    baseline: float = Field(ge=0, allow_inf_nan=False)
    improvement: float = Field(ge=0, le=100)


class ROIRequest(BaseModel):
    departments: list[Department] = Field(min_length=1)
    subscription: float = Field(ge=0, allow_inf_nan=False)
    implementation: float = Field(ge=0, allow_inf_nan=False)
    ramp: int = Field(ge=0, le=12)
    realization: float = Field(ge=0, le=100)


class ScenarioRequest(BaseModel):
    departments: list[Department] = Field(min_length=1)
    subscription: float = Field(ge=0, allow_inf_nan=False)
    implementation: float = Field(ge=0, allow_inf_nan=False)
    ramp: int = Field(ge=0, le=12)


@app.get("/")
def home():
    return {
        "message": "MayaMaya ROI Intelligence API",
        "status": "running"
    }


@app.post("/api/calculate-roi")
def calculate(request: ROIRequest):

    departments = [
        department.model_dump()
        for department in request.departments
    ]

    result = calculate_roi(
        departments=departments,
        subscription=request.subscription,
        implementation=request.implementation,
        ramp=request.ramp,
        realization=request.realization
    )

    return result


@app.post("/api/calculate-scenarios")
def scenarios(request: ScenarioRequest):

    departments = [
        department.model_dump()
        for department in request.departments
    ]

    results = calculate_scenarios(
        departments=departments,
        subscription=request.subscription,
        implementation=request.implementation,
        ramp=request.ramp
    )

    return {
        "scenarios": results
    }
@app.post("/api/recommendations")
def recommendations(request: ROIRequest):

    departments = [
        department.model_dump()
        for department in request.departments
    ]

    roi_results = calculate_roi(
        departments=departments,
        subscription=request.subscription,
        implementation=request.implementation,
        ramp=request.ramp,
        realization=request.realization
    )

    scenario_results = calculate_scenarios(
        departments=departments,
        subscription=request.subscription,
        implementation=request.implementation,
        ramp=request.ramp
    )

    business_recommendations = generate_recommendations(
        roi_results,
        scenario_results
    )

    return {
        "recommendations": business_recommendations
    }
@app.post("/api/ai-insights")
def ai_insights(request: ROIRequest):

    departments = [
        department.model_dump()
        for department in request.departments
    ]

    roi_results = calculate_roi(
        departments=departments,
        subscription=request.subscription,
        implementation=request.implementation,
        ramp=request.ramp,
        realization=request.realization
    )

    scenario_results = calculate_scenarios(
        departments=departments,
        subscription=request.subscription,
        implementation=request.implementation,
        ramp=request.ramp
    )

    recommendations = generate_recommendations(
        roi_results,
        scenario_results
    )

    try:
        insights = generate_ai_insights(
            roi_results,
            scenario_results,
            recommendations
        )

        if not insights or not insights.strip():
            raise ValueError("Empty AI response")

        return {
            "status": "success",
            "source": "openai",
            "insights": insights
        }

    except (OpenAIError, ValueError) as error:
        print("AI ERROR TYPE:", type(error).__name__)
        print("AI HTTP STATUS:", getattr(error, "status_code", None))
        print("AI ERROR CODE:", getattr(error, "code", None))

        return {
            "status": "fallback",
            "source": "rule-based",
            "insights": "\n\n".join(recommendations)
        }