from openai import OpenAI

client = OpenAI(timeout=30.0, max_retries=0)

response = client.responses.create(
    model="gpt-6-luna",
    input=(
        "You are a business intelligence analyst. "
        "Explain the meaning of a projected ROI of 212.50% "
        "and a payback period of 3.12 months. "
        "Use no more than three sentences. "
        "Explain that these are projections, not guarantees."
    ),
    max_output_tokens=500,
    store=False
)

print(response.output_text)