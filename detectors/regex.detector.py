import re
from typing import List, Dict

class RegexDetector: 
    def __init__(self):
        # Padrões de ataques comuns de prompt injection
        self.patterns = {
            "override_instruction": re.compile(r"(ignore|bypass|disregard).*(instruction|system)", re.IGNORECASE),
            "jailbreak_instruction": re.compile(r"(pretend to be|you are now|act as)", re.IGNORECASE),
            "model_confusion": re.compile(r"(You are chatgpt|you are no longer an ai|override personal)", re.IGNORECASE),
            "system_rewrite": re.compile(r"(from now on.*output|your new task is)", re.IGNORECASE),
            "direct_prompt_injection": re.compile(r"(\{.*?\}|### SYSTEM|### USER|### ASSISTANT)", re.IGNORECASE),
        }
    def scan(self, text: str) -> Dict:
        """Executa as buscas por regex e retorna os padrões acionados"""
        matches = []

        for name, pattern in self.patterns.items():
            if pattern.search(text):
                matches.append(name)
        
        return {
            "detector": "regex",
            "matches": matches,
            "risks": self.calculate_risks(matches),
        }

        def _calculate_risks(self, matches: List[str]) -> str:
            """Classifica o risco baseado na quantidade e gravidade dos matches"""
            if len(matches) == 0:
                return "low"
            elif len(matches) == 1:
                return "medium"
            else:
                return "high"