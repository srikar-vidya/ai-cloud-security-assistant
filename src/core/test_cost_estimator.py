from src.core.cost_estimator import CostEstimator

architecture = {
    "compute": "AWS Lambda",
    "api": "API Gateway",
    "database": "DynamoDB",
    "networking": "VPC with private subnets",
    "security": [
        "IAM least privilege",
        "CloudWatch logging",
        "AWS WAF"
    ]
}

def main():
    estimator = CostEstimator()
    result = estimator.estimate(architecture)

    print("=== COST ESTIMATION ===")
    print(result)

if __name__ == "__main__":
    main()
