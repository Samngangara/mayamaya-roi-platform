# MayaMaya ROI Intelligence Engine

An AI-powered, full-stack business intelligence platform designed to help organizations evaluate the potential financial return of workforce AI adoption.

## Business Problem

Organizations often struggle to quantify the potential financial benefits of AI investments before implementation. This platform provides a structured approach to financial assessment, scenario modeling, and executive decision support.

## Key Features

- Interactive company and departmental assessment
- First-year ROI and financial benefit calculations
- Investment payback period analysis
- Conservative, expected, and optimistic scenario modeling
- Automated business recommendations
- AI-generated executive intelligence reports
- Downloadable PDF reports
- REST API integration
- Containerized application deployment

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React, JavaScript, Vite, CSS |
| Backend | Python, FastAPI |
| AI integration | OpenAI API |
| Data validation | Pydantic |
| PDF reporting | jsPDF, AutoTable |
| Testing | Pytest |
| Deployment | Docker, Docker Compose |
| Reverse proxy | Nginx |
| Version control | Git, GitHub |

## System Architecture

```text
User Browser
      |
React Frontend / Nginx
      |
FastAPI REST API
      |
      +-- ROI Calculation Engine
      +-- Scenario Analysis Engine
      +-- Recommendation Engine
      +-- AI Intelligence Engine
                |
            OpenAI API
```

Financial calculations are performed deterministically in Python. The AI layer interprets calculated results and generates executive recommendations rather than acting as the primary financial calculation engine.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Backend health check |
| POST | /api/calculate-roi | Financial assessment |
| POST | /api/calculate-scenarios | Scenario analysis |
| POST | /api/recommendations | Business recommendations |
| POST | /api/ai-insights | AI executive report |

## Example Financial Assessment

The following results are based on fictional company data and illustrative investment assumptions.

| Metric | Projected result |
|---|---:|
| First-year ROI | 212.50% |
| First-year gross benefit | $128,125 |
| Total investment | $41,000 |
| First-year net benefit | $87,125 |
| Payback period | 3.12 months |
| Annualized gross benefit | $153,750 |

## Running the Application

### Prerequisites

- Docker Desktop
- Docker Compose
- OpenAI API key for AI-generated reports

Create a local environment file at `backend/.env` using `backend/.env.example` as a template.

```env
OPENAI_API_KEY=your_openai_api_key_here
```

From the project root, run:

```bash
docker compose up -d --build
```

Access the application at:

```text
http://127.0.0.1:8080
```

Check container status:

```bash
docker compose ps
```

Stop the application:

```bash
docker compose down
```

## Testing

The project includes 37 automated tests covering financial calculations, scenario modeling, recommendations, API validation, and mocked AI integration.

With the backend Python environment activated and dependencies installed, run from the backend directory:

```bash
python -m pytest test_roi.py test_scenario_engine.py test_recommendation_engine.py test_api.py -v
```

End-to-end Docker functionality was also tested across the dashboard, financial calculations, scenarios, recommendations, AI reports, and PDF generation.

## Security and Responsible AI

- API keys are excluded from Git and Docker build contexts.
- Backend secrets are supplied at runtime.
- The backend container runs as a non-root user.
- The frontend is restricted to local access.
- Financial calculations are separated from AI-generated interpretations.
- Rule-based recommendations provide a fallback when AI generation fails.

## Limitations

- Financial results are projections, not guaranteed returns.
- Scenario assumptions require validation against actual business outcomes.
- AI-generated reports require human review.
- Financial inputs submitted for AI analysis are transmitted to the OpenAI API.
- Authentication, persistent assessment storage, and production-grade rate limiting are not implemented.
- This application is intended for local demonstration and portfolio purposes.

## Author

**Samuel Ngangara Boro**

Forward Deployed Engineering Resident

Areas of interest: AI Engineering, Enterprise AI Integration, Industrial AI, and OT/ICS Cybersecurity.

## Disclaimer

This is an independent portfolio prototype inspired by workforce AI adoption and ROI assessment use cases. It is not an official MayaMaya product and does not imply affiliation or endorsement.