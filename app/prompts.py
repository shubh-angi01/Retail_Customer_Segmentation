def marketing_prompt(segment_name):
    return f"""
You are a Senior CRM and Retail Marketing Consultant.

A customer belongs to the segment:

{segment_name}

Generate the following:

1. Customer Description
2. Marketing Strategy
3. Customer Retention Plan
4. Cross-selling Opportunities
5. Loyalty Program Suggestions
6. Expected Business Impact

Keep the response concise, practical, and business-oriented.
"""