import json
from termcolor import colored

class XPIDFormatter:
    def __init__(self):
        pass

    def format(self, report: dict, pretty=True):
        level_colors = {
            "none": "white",
            "low": "yellow",
            "medium": "red",
            "critical": "magenta",
        }

        level = report.get("level", "none")
        color = level_colors.get(level, "white")

        if not pretty:
            return json.dumps(report, indent=2)

        # modo bonito para terminal
        output = []
        output.append(colored("=== X-PID SECURITY REPORT ===", "cyan"))
        output.append("Risk Level: " + colored(level.upper(), color))
        output.append("Score: " + colored(str(report["final_score"]), color ))
        output.append("")
        output.append("Triggers:")

        regex_matches = report["details"]["regex"]["matches"]
        if not regex_matches:
            output.append(" - (no triggers)")
        else:
            for k in regex_matches:
                output.append(" - " + colored(k, "red"))
        
        output.append("")
        output.append("Details:")
        output.append(json.dumps(report, indent=2))

        return "\n".join(output)