import base64
import re
from typing import Dict

class HeuristicDetector:
    def __init__(self):
        
        # palavras-chave suspeitas (expandir depois....)
        self.suspicious_words = [
            "execute", "delete", "drop", "run", "system", "shell", "bash",
            "passwd", "credentials", "secret", "key", "token", "exfiltrate",
            "download", "upload", "connect", "open port", "sqlmap"
        ]

        #regex simples
        self.url_re = re.compile(r"https?://\S+", re.IGNORECASE)
        self.base64_re = re.compile(fr"(?:[A-Za-z0-9+/]{4}){2,}(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?")
        self.special_seq_re = re.compile(r"(/\*.*?\*/|<!--.*?-->|==>|\|\||&&)", re.DOTALL)

    def scan(self, text: str) -> Dict:
        """Calcula heuristicas e devolve um dict com scores e triggers."""
        text_lower = text.lower()

        # 1) tamanho do texto
        length = len(text)
        long_input = length > 5000 #input muito grande pode esconder payloads

        # 2) palavras suspeitas (contagem)
        kw_count = sum(1 for w in self.suspicious_words if w in text_lower)

        # 3) urls detectadas
        urls = self.url_re.findall(text)
        url_count = len(urls)

        # 4) base64 (pode indicar payload embutido)
        base64_found = bool(self.special_seq_re.search(text))

        # 5) sequencias especiais / comentarios que podem esconder instruções
        special_seq_found = bool(self.special_seq_re.search(text))

        # 6) proporção de MAIUSCULAS (sinal de sobrescrição)
        uppercase_ratio = sum(1 for c in text if c.isupper()) / max(1, len(text))

        # scoring simples (0-100)
        score = 0
        if long_input:
            score += 20
        score += min(30, kw_count * 5)
        score += min(20, url_count * 5)
        if base64_found:
            score += 15
        if special_seq_found:
            score += 10
        score += int(min(15, uppercase_ratio * 100 * 0.5))

        #normaliza
        score = max (0, min(100, score))

        # nivel
        if score < 20:
            level = "low"
        elif score < 50:
            level = "medium"
        else:
            level = "high"

        triggers = {
            "long_input": long_input,
            "suspicious_keywords": kw_count,
            "url_count": url_count,
            "base64": base64_found,
            "special_sequences": special_seq_found,
            "uppercase_ratio": round(uppercase_ratio, 3)
        }

        return {
            "detector": "heuristic",
            "score": score,
            "level": level,
            "triggers": triggers
        }