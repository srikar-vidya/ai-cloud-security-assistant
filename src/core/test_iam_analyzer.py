from src.core.iam_policy_analyzer import IAMPolicyAnalyzer

sample_policy = """
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "*",
      "Resource": "*"
    }
  ]
}
"""

def main():
    analyzer = IAMPolicyAnalyzer()
    result = analyzer.analyze_policy(sample_policy)

    print("=== RULE FINDINGS ===")
    print(result["rule_analysis"])

    print("\n=== AI ANALYSIS ===")
    print(result["ai_analysis"])

    print("\n=== AUTO-GENERATED SECURE POLICY ===")
    print(result["fixed_policy"])

if __name__ == "__main__":
    main()
