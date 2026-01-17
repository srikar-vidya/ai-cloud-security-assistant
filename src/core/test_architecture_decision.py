from src.core.architecture_decision_engine import ArchitectureDecisionEngine

requirements = {
    "application_type": "backend_api",
    "expected_users": 50000,
    "traffic_level": "medium",
    "cost_priority": "high",
    "security_priority": "high",
    "scalability": "required",
    "availability": "standard"
}

def main():
    engine = ArchitectureDecisionEngine()
    decision = engine.decide(requirements)

    print("=== ARCHITECTURE DECISION ===")
    print(decision)

if __name__ == "__main__":
    main()
