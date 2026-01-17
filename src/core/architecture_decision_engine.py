class ArchitectureDecisionEngine:
    def decide(self, requirements: dict) -> dict:
        decision = {}

        # Compute decision
        if requirements["application_type"] in ["backend_api", "backend API"]:
            if requirements["traffic_level"] in ["low", "medium"]:
                decision["compute"] = "AWS Lambda"
                decision["api"] = "API Gateway"
            else:
                decision["compute"] = "ECS Fargate"
                decision["api"] = "Application Load Balancer"

        # Database decision
        if requirements["cost_priority"] == "high":
            decision["database"] = "DynamoDB"
        else:
            decision["database"] = "RDS"

        # Networking
        decision["networking"] = "VPC with private subnets"

        # Security baseline
        decision["security"] = [
            "IAM least privilege",
            "CloudWatch logging",
            "AWS WAF"
        ]

        return decision
