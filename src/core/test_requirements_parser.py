from src.core.requirements_parser import RequirementParser

def main():
    user_input = "Build a secure, low-cost backend API for around 50k users"
    
    parser = RequirementParser()
    result = parser.parse(user_input)

    print("=== STRUCTURED REQUIREMENTS ===")
    print(result)

if __name__ == "__main__":
    main()
