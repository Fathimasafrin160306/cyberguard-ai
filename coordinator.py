from cyber_ai_client import generate

def run_agents(message):

    prompt = f"""
You are CyberGuard AI.

Analyze this message:

{message}

Return:

Risk Score (0-100)
Risk Level (Low/Medium/High)
Threat Type

Scam Analysis:
Job Analysis:
Education Advice:
"""

    result = generate(prompt)

    return {
        "scam": result,
        "job": result,
        "education": result
    }