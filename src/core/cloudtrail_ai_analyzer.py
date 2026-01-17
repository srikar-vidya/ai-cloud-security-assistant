from src.llm.openai_client import get_openai_client


class CloudTrailAIAnalyzer:
    def __init__(self):
        self.client = get_openai_client()

    def explain_attack(self, rule_findings: dict) -> str:
        prompt = f"""
You are an AWS Cloud Security SOC analyst.

Given the following CloudTrail attack detections:
1. Explain what happened in simple terms
2. Map each attack to MITRE ATT&CK (Cloud)
3. Explain potential impact
4. Suggest immediate remediation steps

Detections:
{rule_findings}

Respond clearly using bullet points.
"""

        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a cloud security incident responder."},
                {"role": "user", "content": prompt}
            ]
        )

        return response.choices[0].message.content
