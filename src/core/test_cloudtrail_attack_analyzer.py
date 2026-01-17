from src.core.cloudtrail_attack_analyzer import CloudTrailAttackAnalyzer

sample_events = [
    "GetCallerIdentity",
    "CreateUser",
    "AttachUserPolicy",
    "CreateAccessKey"
]

def main():
    analyzer = CloudTrailAttackAnalyzer()
    result = analyzer.analyze(sample_events)

    print("=== RULE-BASED DETECTION ===")
    print(result["rule_detection"])

    print("\n=== AI EXPLANATION + MITRE MAPPING ===")
    print(result["ai_explanation"])

if __name__ == "__main__":
    main()
