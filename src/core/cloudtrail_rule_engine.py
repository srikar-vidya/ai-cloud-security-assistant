class CloudTrailRuleEngine:
    def analyze_events(self, api_calls: list) -> dict:
        findings = []

        api_set = set(api_calls)

        # Privilege Escalation
        if "CreateUser" in api_set and (
            "AttachUserPolicy" in api_set or "PutUserPolicy" in api_set
        ):
            findings.append({
                "attack": "Privilege Escalation",
                "severity": "HIGH",
                "reason": "User creation followed by policy attachment"
            })

        # Persistence
        if "CreateAccessKey" in api_set:
            findings.append({
                "attack": "Persistence",
                "severity": "HIGH",
                "reason": "Access key creation allows long-term access"
            })

        # Reconnaissance
        if api_set.intersection({"GetCallerIdentity", "ListRoles", "ListUsers"}):
            findings.append({
                "attack": "Reconnaissance",
                "severity": "MEDIUM",
                "reason": "Identity or IAM enumeration detected"
            })

        return {
            "attack_findings": findings,
            "risk_level": "HIGH" if findings else "LOW"
        }
