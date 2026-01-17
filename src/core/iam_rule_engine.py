import json


class IAMRuleEngine:
    def evaluate(self, policy_json: str) -> dict:
        findings = []

        policy = json.loads(policy_json)

        for statement in policy.get("Statement", []):
            actions = statement.get("Action", [])
            resources = statement.get("Resource", [])

            if actions == "*" or "*" in actions:
                findings.append({
                    "issue": "Wildcard action",
                    "severity": "HIGH",
                    "reason": "Allows all AWS actions"
                })

            if resources == "*" or "*" in resources:
                findings.append({
                    "issue": "Wildcard resource",
                    "severity": "HIGH",
                    "reason": "Applies permissions to all resources"
                })

            if "iam:*" in actions:
                findings.append({
                    "issue": "IAM full access",
                    "severity": "CRITICAL",
                    "reason": "Enables privilege escalation"
                })

        return {
            "rule_findings": findings,
            "rule_risk": "HIGH" if findings else "LOW"
        }
