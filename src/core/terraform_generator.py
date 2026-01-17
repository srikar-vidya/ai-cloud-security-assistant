class TerraformGenerator:
    def generate(self, architecture: dict) -> dict:
        files = {}

        # Provider
        files["provider.tf"] = """
provider "aws" {
  region = "us-east-1"
}
"""

        # DynamoDB
        if architecture.get("database") == "DynamoDB":
            files["dynamodb.tf"] = """
resource "aws_dynamodb_table" "app_table" {
  name         = "app-table"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "id"

  attribute {
    name = "id"
    type = "S"
  }

  server_side_encryption {
    enabled = true
  }
}
"""

        # Lambda
        if architecture.get("compute") == "AWS Lambda":
            files["lambda.tf"] = """
resource "aws_iam_role" "lambda_role" {
  name = "lambda_execution_role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect = "Allow"
      Principal = {
        Service = "lambda.amazonaws.com"
      }
      Action = "sts:AssumeRole"
    }]
  })
}

resource "aws_lambda_function" "app_lambda" {
  function_name = "app_lambda"
  role          = aws_iam_role.lambda_role.arn
  handler       = "index.handler"
  runtime       = "python3.10"

  filename = "lambda.zip"
}
"""

        # API Gateway
        if architecture.get("api") == "API Gateway":
            files["apigateway.tf"] = """
resource "aws_apigatewayv2_api" "http_api" {
  name          = "app-api"
  protocol_type = "HTTP"
}
"""

        return files
