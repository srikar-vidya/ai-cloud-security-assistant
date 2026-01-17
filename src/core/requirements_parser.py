from src.llm.openai_client import get_openai_client


class RequirementParser:
    def __init__(self):
        self.client = get_openai_client()

    def parse(self, user_input: str) -> dict:
        prompt = f"""
You are a senior AWS Cloud Architect.

Convert the following user requirement into structured JSON.

Rules:
- Output ONLY valid JSON
- No explanations
- Use these keys exactly:
  application_type
  expected_users
  traffic_level (low / medium / high)
  cost_priority (low / medium / high)
  security_priority (low / medium / high)
  scalability (required / optional)
  availability (standard / high)

User requirement:
{user_input}
"""

        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You extract cloud architecture requirements."},
                {"role": "user", "content": prompt}
            ]
        )

        return response.choices[0].message.content
