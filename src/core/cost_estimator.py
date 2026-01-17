class CostEstimator:
    def estimate(self, architecture: dict) -> dict:
        cost = {
            "monthly_estimate": "LOW",
            "drivers": [],
            "notes": []
        }

        if architecture.get("compute") == "AWS Lambda":
            cost["drivers"].append("Pay-per-use serverless compute")
            cost["notes"].append("Low cost for low to medium traffic")

        if architecture.get("database") == "DynamoDB":
            cost["drivers"].append("On-demand NoSQL pricing")
            cost["notes"].append("Scales well without fixed cost")

        if architecture.get("api") == "API Gateway":
            cost["drivers"].append("Request-based API pricing")

        cost["notes"].append(
            "Costs will increase linearly with request volume"
        )

        return cost
