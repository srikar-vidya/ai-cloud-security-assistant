from src.core.cloudtrail_rule_engine import CloudTrailRuleEngine
from src.core.cloudtrail_ai_analyzer import CloudTrailAIAnalyzer


class CloudTrailAttackAnalyzer:
    def __init__(self):
        self.rule_engine = CloudTrailRuleEngine()
        self.ai_analyzer = CloudTrailAIAnalyzer()

    def analyze(self, api_calls: list) -> dict:
        rule_results = self.rule_engine.analyze_events(api_calls)
        ai_explanation = self.ai_analyzer.explain_attack(rule_results)

        return {
            "rule_detection": rule_results,
            "ai_explanation": ai_explanation
        }
