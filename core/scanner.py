from detectors.regex_detector import RegexDetector
from detectors.heuristic_detector import HeuristicDetector

class XPIDScanner:
    def __init__(self):
        self.regex = RegexDetector()
        self.heuristic = HeuristicDetector()

    def scan(self, text: str):
        #roda cada detector
        regex_result = self.regex.scan(text)
        heur_result = self.heuristic.scan(text)

        #combina scores
        final_score = min(
            regex_result["score"] * 0.6 +
            max(0, heur_result.get("score", 0)) * 0.4,
            100
        ) 

        #define nivel de risco
        level = (
            "none" if final_score == 0 else
            "low" if final_score <= 25 else
            "medium" if final_score <= 50 else
            "high" if final_score <= 75 else
            "critical"
        )

        #relatorio final
        return{
            "scanner": "X-PID Security Core",
            "input_length": len(text),
            "final_score": round(final_score, 2),
            "level": level,
            "details":{
                "regex": regex_result,
                "Heuristic": heur_result
            }
        }