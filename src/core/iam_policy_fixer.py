from src.llm.openai_client import get_openai_client


class IAMPolicyFixer:
    def __init__(self):
        self.client = get_openai_client()

    def generate_fix(self, insecure_policy: str) -> str:
        prompt = f"""
You are an AWS IAM security expert.

Given the following INSECURE IAM policy:
1. Generate a more secure, least-privilege version
2. Remove wildcard actions and resources
3. Use example ARNs where exact ARNs are unknown
4. Keep the policy functional
5. Output ONLY valid JSON (no explanation text)

Insecure Policy:
{insecure_policy}
"""

        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You generate secure IAM policies."},
                {"role": "user", "content": prompt}
            ]
        )

        return response.choices[0].message.content
