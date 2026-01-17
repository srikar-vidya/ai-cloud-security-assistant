from src.core.cloudtrail_rule_engine import CloudTrailRuleEngine

sample_events = [
    "GetCallerIdentity",
    "CreateUser",
    "AttachUserPolicy",
    "CreateAccessKey"
]

def main():
    engine = CloudTrailRuleEngine()
    result = engine.analyze_events(sample_events)

    print("=== CLOUDTRAIL ATTACK DETECTION ===")
    print(result)

if __name__ == "__main__":
    main()
