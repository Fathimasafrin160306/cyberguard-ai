from cyber_ai_client import generate

def educate_user(message):

    prompt = f"""
You are a cyber awareness trainer.

Explain:

1. What scam is detected
2. Why it is dangerous
3. How users can stay safe

Message:
{message}
"""

    return generate(prompt)