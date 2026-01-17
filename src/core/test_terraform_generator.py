from src.core.terraform_generator import TerraformGenerator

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
    generator = TerraformGenerator()
    files = generator.generate(architecture)

    print("=== GENERATED TERRAFORM FILES ===")
    for filename, content in files.items():
        print(f"\n--- {filename} ---")
        print(content)

if __name__ == "__main__":
    main()
