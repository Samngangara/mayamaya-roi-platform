import { useState } from 'react'
import ReactMarkdown from 'react-markdown'
import { jsPDF } from 'jspdf'
import autoTable from 'jspdf-autotable'
import './App.css'
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? 'http://127.0.0.1:8001';

function App() {
  const [step, setStep] = useState(0)
  const [company, setCompany] = useState('')
  const [industry, setIndustry] = useState('')
  const [employees, setEmployees] = useState('')

  const [subscription, setSubscription] = useState(3000)
const [implementation, setImplementation] = useState(5000)
const [ramp, setRamp] = useState(2)
const [realization, setRealization] = useState(75)

  const [departments, setDepartments] = useState([
  {
    name: 'Sales',
    metric: 'Annual gross profit',
    baseline: '',
    improvement: 3
  },
  {
    name: 'Marketing',
    metric: 'Annual campaign rework and agency costs',
    baseline: '',
    improvement: 10
  },
  {
    name: 'Operations',
    metric: 'Annual overtime and rework costs',
    baseline: '',
    improvement: 10
  },
  {
    name: 'Accounting',
    metric: 'Annual reporting and consulting costs',
    baseline: '',
    improvement: 10
  },
  {
    name: 'Technology',
    metric: 'Annual contractor and technical rework costs',
    baseline: '',
    improvement: 10
  }
])
function updateDepartment(index, field, value) {
  setDepartments(previous =>
    previous.map((department, i) =>
      i === index
        ? { ...department, [field]: value }
        : department
    )
  )
}
async function handleCalculate(event) {
  event.preventDefault()

  setAiInsights('')
setAiError('')
setAiSource('')
setAssessmentPayload(null)

  setLoading(true)
  setError('')
  setResults(null)
  setScenarios([])
setRecommendations([])
  try {
    const payload = {
      departments: departments.map(department => ({
        name: department.name,
        baseline: Number(department.baseline),
        improvement: Number(department.improvement)
      })),
      subscription: Number(subscription),
      implementation: Number(implementation),
      ramp: Number(ramp)
    }

    const roiResponse = await fetch(
      `${API_BASE_URL}/api/calculate-roi`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          ...payload,
          realization: Number(realization)
        })
      }
    )

    if (!roiResponse.ok) {
      throw new Error(
        `ROI API failed: HTTP ${roiResponse.status}`
      )
    }

    const roiData = await roiResponse.json()

    const scenarioResponse = await fetch(
     `${API_BASE_URL}/api/calculate-scenarios`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(payload)
      }
    )

    if (!scenarioResponse.ok) {
      throw new Error(
        `Scenario API failed: HTTP ${scenarioResponse.status}`
      )
    }

    const scenarioData = await scenarioResponse.json()
    const recommendationResponse = await fetch(
 `${API_BASE_URL}/api/recommendations`,
  {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      ...payload,
      realization: Number(realization)
    })
  }
)

if (!recommendationResponse.ok) {
  throw new Error(
    `Recommendations API failed: HTTP ${recommendationResponse.status}`
  )
}

const recommendationData = await recommendationResponse.json()

setRecommendations(recommendationData.recommendations)

    setResults(roiData)
    setScenarios(scenarioData.scenarios)

    console.log('ROI Results:', roiData)
    console.log('Scenario Results:', scenarioData.scenarios)

    setAssessmentPayload({
  ...payload,
  realization: Number(realization)
})
    setStep(4)

  } catch (err) {
    setError(err.message)

  } finally {
    setLoading(false)
  }
}
async function handleGenerateAI() {
  if (!assessmentPayload || aiLoading) return

  setAiLoading(true)
  setAiError('')
  setAiInsights('')
  setAiSource('')

  try {
    const response = await fetch(
      `${API_BASE_URL}/api/ai-insights`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(assessmentPayload)
      }
    )

    if (!response.ok) {
      throw new Error(`AI API failed: HTTP ${response.status}`)
    }

    const data = await response.json()

    setAiInsights(data.insights)
    setAiSource(data.source)

  } catch (err) {
    setAiError(err.message)

  } finally {
    setAiLoading(false)
  }
}
function handleDownloadPDF() {
  if (!results) return

  const doc = new jsPDF()

  const money = (value) =>
    value == null
      ? 'N/A'
      : `$${Number(value).toLocaleString('en-US', {
          minimumFractionDigits: 2,
          maximumFractionDigits: 2
        })}`

  const percent = (value) =>
    value == null ? 'N/A' : `${value.toFixed(2)}%`

  // Report header
  doc.setFillColor(20, 36, 59)
  doc.rect(0, 0, 210, 38, 'F')

  doc.setTextColor(255, 255, 255)
  doc.setFontSize(24)
  doc.text('MayaMaya ROI Intelligence', 14, 16)

  doc.setFontSize(12)
  doc.text('Executive Financial Report', 14, 27)

  // Company information
  doc.setTextColor(30, 41, 59)
  doc.setFontSize(11)

  doc.text(`Company: ${company}`, 14, 49)
  doc.text(`Industry: ${industry}`, 14, 56)
  doc.text(`Employees: ${employees}`, 14, 63)
  doc.text(
    `Report Date: ${new Date().toLocaleDateString()}`,
    14,
    70
  )

  // Financial summary
  doc.setFontSize(16)
  doc.setTextColor(13, 148, 136)
  doc.text('Executive Financial Summary', 14, 84)

  autoTable(doc, {
    startY: 90,
    head: [['Financial Metric', 'Projected Value']],
    body: [
      ['Projected ROI', percent(results.roi)],
      ['Total Benefit', money(results.total_benefit)],
      ['Total Investment', money(results.total_investment)],
      ['Net Benefit', money(results.net_benefit)],
      [
        'Payback Period',
        results.payback_period == null
          ? 'Not reached'
          : `${results.payback_period.toFixed(2)} months`
      ],
      [
        'Benefit-to-Cost Ratio',
        results.benefit_cost_ratio == null
          ? 'N/A'
          : `${results.benefit_cost_ratio.toFixed(2)}x`
      ],
      ['Monthly Net Benefit', money(results.monthly_net_benefit)],
      ['Annual Benefit Run Rate', money(results.annual_run_rate)]
    ],
    headStyles: {
      fillColor: [13, 148, 136]
    },
    theme: 'striped'
  })
  // Department financial breakdown
doc.addPage()

doc.setFontSize(18)
doc.setTextColor(13, 148, 136)
doc.text('Department Financial Breakdown', 14, 20)

autoTable(doc, {
  startY: 28,
  head: [
    ['Department', 'Annual Benefit', 'First-Year Benefit']
  ],
  body: results.departments.map((department) => [
    department.name,
    money(department.annual_benefit),
    money(department.first_year_benefit)
  ]),
  headStyles: {
    fillColor: [13, 148, 136]
  },
  theme: 'striped'
})

// Scenario comparison
doc.setFontSize(16)
doc.setTextColor(13, 148, 136)

const scenarioY = doc.lastAutoTable.finalY + 15

doc.text('Financial Scenario Comparison', 14, scenarioY)

autoTable(doc, {
  startY: scenarioY + 7,
  head: [
    ['Scenario', 'Realization', 'ROI', 'Net Benefit']
  ],
  body: scenarios.map((scenario) => [
    scenario.scenario,
    `${scenario.realization}%`,
    percent(scenario.roi),
    money(scenario.net_benefit)
  ]),
  headStyles: {
    fillColor: [20, 36, 59]
  },
  theme: 'striped'
})
// Executive business recommendations
doc.addPage()

doc.setFontSize(18)
doc.setTextColor(13, 148, 136)
doc.text('Executive Business Recommendations', 14, 20)

autoTable(doc, {
  startY: 28,
  head: [['No.', 'Business Recommendation']],
  body: recommendations.map((recommendation, index) => [
    index + 1,
    recommendation
  ]),
  headStyles: {
    fillColor: [13, 148, 136]
  },
  columnStyles: {
    0: { cellWidth: 15 },
    1: { cellWidth: 167 }
  },
  theme: 'striped'
})

// AI executive analysis
if (aiInsights) {
  doc.addPage()

  doc.setFontSize(18)
  doc.setTextColor(13, 148, 136)

  doc.text(
    aiSource === 'openai'
      ? 'AI Executive Analysis'
      : 'Rule-Based Executive Analysis',
    14,
    20
  )

  const cleanInsights = aiInsights
    .replace(/^#{1,6}\s+/gm, '')
    .replace(/\*\*/g, '')
    .replace(/`/g, '')
    .replace(/[–—]/g, '-')
    .replace(/[‘’]/g, "'")
    .replace(/[“”]/g, '"')

  autoTable(doc, {
    startY: 30,
    body: [[cleanInsights]],
    theme: 'plain',
    styles: {
      fontSize: 11,
      textColor: [30, 41, 59],
      cellPadding: 3,
      overflow: 'linebreak'
    },
    margin: {
      top: 20,
      bottom: 20,
      left: 14,
      right: 14
    }
  })
}
  // Financial disclaimer
  const disclaimer = doc.splitTextToSize(
    'Disclaimer: These financial results are projections based on supplied assumptions and do not guarantee actual returns.',
    182
  )

  let y = doc.lastAutoTable.finalY + 12

  if (y + disclaimer.length * 5 > 280) {
    doc.addPage()
    y = 20
  }

  doc.setFontSize(10)
  doc.setTextColor(100, 116, 139)
  doc.text(disclaimer, 14, y)

  // Download report
  doc.save('MayaMaya-Executive-ROI-Report.pdf')
}

   

const [results, setResults] = useState(null)
const [scenarios, setScenarios] = useState([])
const [recommendations, setRecommendations] = useState([])
const [aiInsights, setAiInsights] = useState('')
const [aiLoading, setAiLoading] = useState(false)
const [aiError, setAiError] = useState('')
const [aiSource, setAiSource] = useState('')
const [assessmentPayload, setAssessmentPayload] = useState(null)
const [loading, setLoading] = useState(false)
const [error, setError] = useState('')
  return (
    <div>
      <header>
        <h1>MayaMaya</h1>
        <p>Workforce ROI Intelligence</p>
      </header>

      <main>
        {step === 0 && (
          <section>
            <h2>Discover the financial value of your workforce</h2>

            <p>
              Calculate the potential economic benefits
              of better workforce decisions.
            </p>

            <button onClick={() => setStep(1)}>
              Start ROI Assessment
            </button>
          </section>
        )}

        {step === 1 && (
          <section>
            <h2>Company Profile</h2>

            <form
              className="assessment-form"
              onSubmit={(event) => {
                event.preventDefault()
                setStep(2)
              }}
            >
              <label htmlFor="company">Company Name</label>
              <input
                id="company"
                type="text"
                value={company}
                onChange={(event) => setCompany(event.target.value)}
                required
              />

              <label htmlFor="industry">Industry</label>
              <select
                id="industry"
                value={industry}
                onChange={(event) => setIndustry(event.target.value)}
                required
              >
                <option value="">Select industry</option>
                <option>Technology</option>
                <option>Manufacturing</option>
                <option>Healthcare</option>
                <option>Financial Services</option>
                <option>Retail</option>
                <option>Other</option>
              </select>

              <label htmlFor="employees">Number of Employees</label>
              <input
                id="employees"
                type="number"
                min="1"
                step="1"
                value={employees}
                onChange={(event) => setEmployees(event.target.value)}
                required
              />

              <button type="submit">Continue</button>

              <button
                type="button"
                onClick={() => setStep(0)}
              >
                Go Back
              </button>
            </form>
          </section>
        )}
{step === 2 && (
  <section>
    <h2>Department Assessment</h2>

    <p>
      {company} | {industry} | {employees} employees
    </p>

    <form
      onSubmit={(event) => {
        event.preventDefault()
        setStep(3)
      }}
    >
      <div className="department-grid">
        {departments.map((department, index) => (
          <div
            className="department-card"
            key={department.name}
          >
            <h3>{department.name}</h3>

            <label htmlFor={`baseline-${index}`}>
              {department.metric} ($)
            </label>

            <input
              id={`baseline-${index}`}
              type="number"
              min="0"
              step="0.01"
              value={department.baseline}
              onChange={(event) =>
                updateDepartment(
                  index,
                  'baseline',
                  event.target.value
                )
              }
              required
            />

            <label htmlFor={`improvement-${index}`}>
              Assumed improvement:
              {department.improvement}%
            </label>

            <input
              id={`improvement-${index}`}
              type="range"
              min="0"
              max="30"
              value={department.improvement}
              onChange={(event) =>
                updateDepartment(
                  index,
                  'improvement',
                  Number(event.target.value)
                )
              }
            />
          </div>
        ))}
      </div>

      <button type="button" onClick={() => setStep(1)}>
        Go Back
      </button>

      <button type="submit">
        Continue
      </button>
    </form>
  </section>
)}

{step === 3 && (
  <section>
    <h2>Investment Assessment</h2>

    <p>Estimate your investment in MayaMaya.</p>

    <form
  className="assessment-form"
  onSubmit={handleCalculate}
>
      <label htmlFor="subscription">
        Monthly Subscription ($)
      </label>

      <input
        id="subscription"
        type="number"
        min="0"
        step="0.01"
        value={subscription}
        onChange={(event) =>
          setSubscription(event.target.value)
        }
        required
      />

      <label htmlFor="implementation">
        Implementation and Training Cost ($)
      </label>

      <input
        id="implementation"
        type="number"
        min="0"
        step="0.01"
        value={implementation}
        onChange={(event) =>
          setImplementation(event.target.value)
        }
        required
      />

      <label htmlFor="ramp">
        Months Before Benefits Begin: {ramp}
      </label>

      <input
        id="ramp"
        type="range"
        min="0"
        max="12"
        value={ramp}
        onChange={(event) =>
          setRamp(Number(event.target.value))
        }
      />

      <label htmlFor="realization">
        Benefit Realization: {realization}%
      </label>

      <input
        id="realization"
        type="range"
        min="0"
        max="100"
        step="5"
        value={realization}
        onChange={(event) =>
          setRealization(Number(event.target.value))
        }
      />

      <p>
        Estimated First-Year Investment:
        {' $'}
        {(
          Number(subscription) * 12 +
          Number(implementation)
        ).toLocaleString('en-US')}
      </p>

      <button type="button" onClick={() => setStep(2)}>
        Go Back
      </button>

      <button type="submit" disabled={loading}>
  {loading ? 'Calculating...' : 'Calculate ROI'}
</button>

{error && (
  <p role="alert" style={{ color: 'red' }}>
    {error}
  </p>
)}
    </form>
  </section>
)}

{step === 4 && results && (
  <section>
    <h2>ROI Results</h2>

    <p>Financial assessment for {company}</p>

   <div className="results-grid">
  {[
    {
      label: 'Projected ROI',
      value: results.roi == null
        ? 'N/A'
        : `${results.roi.toFixed(2)}%`
    },
    {
      label: 'Total Benefit',
      value: `$${results.total_benefit.toLocaleString('en-US')}`
    },
    {
      label: 'Total Investment',
      value: `$${results.total_investment.toLocaleString('en-US')}`
    },
    {
      label: 'Net Benefit',
      value: `$${results.net_benefit.toLocaleString('en-US')}`
    },
    {
      label: 'Payback Period',
      value: results.payback_period == null
        ? 'Not reached'
        : `${results.payback_period.toFixed(2)} months`
    },
    {
      label: 'Benefit-to-Cost Ratio',
      value: results.benefit_cost_ratio == null
        ? 'N/A'
        : `${results.benefit_cost_ratio.toFixed(2)}x`
    },
    {
      label: 'Monthly Net Benefit',
      value: `$${results.monthly_net_benefit.toLocaleString('en-US')}`
    },
    {
      label: 'Annual Benefit Run Rate',
      value: `$${results.annual_run_rate.toLocaleString('en-US')}`
    }
  ].map(metric => (
    <div className="result-card" key={metric.label}>
      <h3>{metric.label}</h3>
      <h2>{metric.value}</h2>
    </div>
  ))}
</div>
<div className="department-breakdown">
  <h2>Financial Benefits by Department</h2>

  {results.departments.map(department => (
    <div className="benefit-row" key={department.name}>

      <div className="benefit-label">
        <strong>{department.name}</strong>

        <span>
          ${department.first_year_benefit.toLocaleString('en-US')}
        </span>
      </div>

      <div className="bar-track">
        <div
          className="bar-fill"
          style={{
            width: `${
              results.total_benefit > 0
                ? department.first_year_benefit /
                  results.total_benefit * 100
                : 0
            }%`
          }}
        />
      </div>

    </div>
  ))}
</div>
<div className="scenario-section">
  <h2>Financial Scenario Analysis</h2>

  <p>
    Compare potential returns under different
    benefit realization assumptions.
  </p>

  <div className="results-grid">

    {scenarios.map(scenario => (
      <div
        className="result-card"
        key={scenario.scenario}
      >
        <h3>{scenario.scenario}</h3>

        <p>
          {scenario.realization}% Benefit Realization
        </p>

        <h2>
          {scenario.roi == null
            ? 'N/A'
            : `${scenario.roi.toFixed(2)}%`}
        </h2>

        <p>Projected ROI</p>

        <hr />

        <p>
          Total Benefit:
          {' '}
          ${scenario.total_benefit.toLocaleString(
            'en-US',
            { maximumFractionDigits: 2 }
          )}
        </p>

        <p>
          Net Benefit:
          {' '}
          ${scenario.net_benefit.toLocaleString(
            'en-US',
            { maximumFractionDigits: 2 }
          )}
        </p>

        <p>
          Payback:
          {' '}
          {scenario.payback_period == null
            ? 'Not reached'
            : `${scenario.payback_period.toFixed(2)} months`}
        </p>

      </div>
    ))}

  </div>

  <p>
    Scenarios use fixed realization assumptions
    of 50%, 75%, and 100%.
    Actual financial outcomes may differ.
  </p>
</div>
<div className="department-breakdown">

  <h2>Projected ROI by Scenario</h2>

  {scenarios.map((scenario, index) => (
    <div
      className="benefit-row"
      key={scenario.scenario}
    >

      <div className="benefit-label">
        <strong>{scenario.scenario}</strong>

        <span>
          {scenario.roi == null
            ? 'N/A'
            : `${scenario.roi.toFixed(2)}%`}
        </span>
      </div>

      <div className="bar-track">
        <div
          className="bar-fill"
          style={{
            width: `${
              Math.abs(scenario.roi ?? 0) /
              Math.max(
                1,
                ...scenarios.map(
                  s => Math.abs(s.roi ?? 0)
                )
              ) * 100
            }%`,
            backgroundColor:
              scenario.roi < 0
                ? '#dc2626'
                : ['#94a3b8', '#0d9488', '#2563eb'][index]
          }}
        />
      </div>

    </div>
  ))}

  <p>
    Bar lengths represent ROI magnitude.
    Red indicates negative returns.
  </p>
<div className="recommendations-section">

  <h2>Executive Business Recommendations</h2>

  <p>
    Business insights based on your financial assessment.
  </p>

  {recommendations.map((recommendation, index) => (

    <div className="recommendation-card" key={index}>

      <div className="recommendation-number">
        {index + 1}
      </div>

      <div className="recommendation-text">
        {recommendation}
      </div>

    </div>

  ))}

  <p className="recommendation-disclaimer">
    Recommendations are based on projected financial
    outcomes, not guaranteed returns.
  </p>

</div>
</div>
<div className="ai-section">
  <h2>AI Executive Intelligence</h2>

  <p>
    Generate an executive report based on your
    financial assessment and projected ROI.
  </p>

  <button
    type="button"
    onClick={handleGenerateAI}
    disabled={aiLoading || !assessmentPayload}
  >
    {aiLoading
      ? 'Generating AI Report...'
      : 'Generate AI Executive Report'}
  </button>

  {aiError && (
    <p role="alert" style={{ color: 'red' }}>
      {aiError}
    </p>
  )}

  {aiInsights && (
    <div className="ai-report">
      <h3>
        {aiSource === 'openai'
          ? 'AI-Generated Executive Report'
          : 'Rule-Based Executive Report'}
      </h3>

      <div className="ai-markdown">
  <ReactMarkdown>
    {aiInsights}
  </ReactMarkdown>
</div>

      <p className="ai-disclaimer">
        These insights are based on financial
        projections and do not guarantee actual returns.
      </p>
    </div>
  )}
</div>
<button
  type="button"
  onClick={handleDownloadPDF}
  disabled={!results || aiLoading}
  className="download-pdf-button"
>
  Download Executive PDF Report
</button>
    <button onClick={() => setStep(3)}>
      Edit Investment
    </button>

  </section>
)}
        
      </main>
    </div>
  )
}

export default App