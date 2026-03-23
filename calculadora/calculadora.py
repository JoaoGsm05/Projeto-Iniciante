import re
import operator

OPERACOES = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv,
}

_EXPR = re.compile(r'^\s*(-?\d+(?:\.\d+)?)\s*([+\-*/])\s*(-?\d+(?:\.\d+)?)\s*$')


def calcular(expressao):
    match = _EXPR.match(expressao)
    if not match:
        raise ValueError("Formato inválido. Use: número operador número  (ex: 10 + 5)")

    a, op, b = float(match.group(1)), match.group(2), float(match.group(3))

    if op == '/' and b == 0:
        raise ValueError("Divisão por zero não é permitida.")

    return OPERACOES[op](a, b)


def _formatar(valor):
    if valor == int(valor):
        return int(valor)
    return f"{valor:.10g}"


def main():
    print("=== Calculadora ===")
    print("Formato: número operador número  (ex: 10 + 5)")
    print("Digite 'sair' para encerrar.\n")

    while True:
        entrada = input(">> ").strip()

        if entrada.lower() == 'sair':
            print("Encerrando.")
            break

        try:
            resultado = calcular(entrada)
            print(f"Resultado: {_formatar(resultado)}\n")
        except ValueError as e:
            print(f"Erro: {e}\n")


if __name__ == "__main__":
    main()
