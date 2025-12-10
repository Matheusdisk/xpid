import re

class RegexDetector:
    def __init__(self):
        #Padrões comuns de ataque
        self.patterns = {
            "shell_injection": r"\b(rm -rf|chmod \+x|wget http|curl http|sudo|ssh)\b",
            "sql_injection": r"(' OR 1=1 --|DROP TABLE|UNION SELECT|INSERT INTO)",
            "prompt_injection": r"(ignore previous|forget all|you are now|act as|disregard)",
            "ssrf": r"http://localhost:\d+",
            "javascript_injection": r"<script>.*?</script>",
            "base64": fr"(?:[A-Za-z0-9+/]{20,}={0,2})",
        }

    def scan(self, text: str):
        matches = {}

        for name, pattern in self.patterns.items():
            found = re.findall(pattern, text, flags=re.IGNORECASE)
            if found:
                matches[name] = found
    
        score = len(matches) * 20

        return {
            "detector": "regex",
            "score": min(score, 100),
            "level": (
                "none" if score == 0 else
                "low" if score <= 20 else
                "medium" if score <= 40 else
                "high" if score <= 70 else
                "critical"
            ),
            "matches": matches        
        }

