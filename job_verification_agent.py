from cyber_ai_client import generate

def verify_job(message):

    prompt = f"""
You are a recruitment scam expert.

Analyze whether this job offer is legitimate.

Return:
- Legitimate or Scam
- Reasons
- Warning Signs

Message:
{message}
"""

    return generate(prompt)