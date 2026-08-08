import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_marketing_recommendation(
    segment_name,
    customer_count,
    avg_recency,
    avg_frequency,
    avg_monetary
):
    prompt = f"""
You are a Senior CRM and Retail Marketing Consultant.

You are analyzing a customer segment from a real retail
customer segmentation model.

Customer Segment:
{segment_name}

Number of Customers:
{customer_count}

Average Recency:
{avg_recency:.2f} days

Average Frequency:
{avg_frequency:.2f} invoices

Average Monetary Value:
{avg_monetary:.2f}

Based ONLY on the customer information provided above,
create a practical business action plan.

Provide the following sections:

## 1. Customer Profile
Explain the purchasing behavior of this segment.

## 2. Marketing Strategy
Give 3-4 practical marketing actions.

## 3. Customer Retention Plan
Explain how the business should retain these customers.

## 4. Cross-Selling and Upselling Opportunities
Suggest relevant ways to increase customer value.

## 5. Loyalty Strategy
Suggest appropriate loyalty or engagement initiatives.

## 6. Expected Business Impact
Explain the likely business benefits such as retention,
revenue growth, customer lifetime value, or cost efficiency.

Do not invent exact revenue or ROI percentages.
Keep the recommendations realistic and directly connected
to the provided customer metrics.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return response.text


# -------------------------------------------------
# Executive Summary Generator
# -------------------------------------------------

def generate_executive_summary(
    segment_name,
    customer_count,
    avg_recency,
    avg_frequency,
    avg_monetary
):

    prompt = f"""
You are a Business Analyst interpreting the output of a
customer segmentation model.

Customer Segment:
{segment_name}

Number of Customers:
{customer_count}

Average Recency:
{avg_recency:.2f} days

Average Frequency:
{avg_frequency:.2f} invoices

Average Monetary Value:
{avg_monetary:.2f}

Write a concise executive summary explaining what this
customer segment represents.

The summary should:

1. Identify the overall purchasing behavior of this segment.
2. Interpret what the Recency, Frequency, and Monetary
   values indicate.
3. Highlight the most important characteristic or takeaway
   about this segment.

IMPORTANT:
- Use the actual metrics when they add meaningful context.
- Do NOT simply list the metrics because they are already
  visible in the dashboard.
- Do NOT provide marketing strategies.
- Do NOT provide retention plans.
- Do NOT suggest campaigns.
- Do NOT provide cross-selling or upselling ideas.
- Do NOT provide loyalty recommendations.
- Do NOT provide ROI or revenue estimates.
- Do NOT provide detailed business actions.

The purpose of this summary is to help a manager quickly
UNDERSTAND the selected customer segment.

Keep the summary between 50 and 80 words.

Use concise, professional business language.
Avoid unnecessary explanations or repetition.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return response.text