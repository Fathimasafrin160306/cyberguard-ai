from engine import hybrid_analyze


def run_agents(text, use_api=False):

    result = hybrid_analyze(text, use_api)

    scam_report = f"""
🧠 Scam Detection Report
Risk Score: {result['score']}
Risk Level: {result['label']}

{result['explanation']}
"""

    job_report = f"""
💼 Job Verification Report
Status: {result['label']}
Recommendation: {'Reject' if result['score'] > 60 else 'Possibly Safe'}
"""

    education_report = f"""
🎓 Education Agent Report

Key Learnings:
- Never share OTP or banking details
- Fake jobs often ask for money
- Suspicious links are dangerous

AI Insight:
{result['explanation']}
"""

    return {
        "scam": scam_report,
        "job": job_report,
        "education": education_report,
        "score": result["score"],
        "label": result["label"],
        "source": result["source"]
    }