from src.llm.openai_client import get_openai_client
from src.core.iam_rule_engine import IAMRuleEngine
from src.core.iam_policy_fixer import IAMPolicyFixer


class IAMPolicyAnalyzer:
    def __init__(self):
        self.client = get_openai_client()
        self.rule_engine = IAMRuleEngine()
        self.fixer = IAMPolicyFixer()

    def analyze_policy(self, policy_json: str) -> dict:
        rule_result = self.rule_engine.evaluate(policy_json)

        analysis_prompt = f"""
Analyze the IAM policy security risks and explain them clearly.

IAM Policy:
{policy_json}

Rule Findings:
{rule_result}
"""

        ai_analysis = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a cloud security assistant."},
                {"role": "user", "content": analysis_prompt}
            ]
        ).choices[0].message.content

        fixed_policy = self.fixer.generate_fix(policy_json)

        return {
            "rule_analysis": rule_result,
            "ai_analysis": ai_analysis,
            "fixed_policy": fixed_policy
        }
