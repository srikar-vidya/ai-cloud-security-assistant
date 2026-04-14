from src.llm.openai_client import get_openai_client

def main():
    client = get_openai_client()

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": "Explain IAM least privilege in AWS in one paragraph"
            }
        ]
    )

    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()

