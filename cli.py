import argparse
from core.scanner import XPIDScanner
from core.formatter import XPIDFormatter

def main():
    parser = argparse.ArgumentParser(description="X-PID Prompt injection Detector")
    parser.add_argument("input", type=str, help="Texto ou arquivo a ser analisado")
    parser.add_argument("--file", action="store_true", help="Indica que o input é um arquivo")
    parser.add_argument("--raw", action="store_true", help="Output em JSON bruto")

    args = parser.parse_args()

    scanner = XPIDScanner()        # ← instância correta
    formatter = XPIDFormatter()    # ← instância correta
    
    #le o arquivo ou texto direto
    if args.file:
        try:
            with open(args.input, "r", encoding="utf-8") as f:
                text = f.read()
        except FileNotFoundError:
            print("Arquivo não encontrado.")
            return
    else:
        text = args.input

    report = scanner.scan(text)
    print(formatter.format(report, pretty=not args.raw))

if __name__ == "__main__":
    main()

