from cyber_ai_client import generate

def analyze_scam(message):

    prompt = f"""
You are a cybersecurity expert.

Analyze this message.

Return exactly in this format:

Risk Score: <0-100>
Risk Level: Low/Medium/High
Threat Type: <Threat>

Red Flags:
- point 1
- point 2
- point 3

Message:
{message}
"""

    return generate(prompt)