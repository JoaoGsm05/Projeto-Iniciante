def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        raise ValueError("Divisão por zero não é permitida.")
    return a / b

def calcular(expressao):
    operacoes = {
        '+': somar,
        '-': subtrair,
        '*': multiplicar,
        '/': dividir,
    }

    for op in ('+', '-', '*', '/'):
        if op in expressao:
            partes = expressao.split(op, 1)
            a = float(partes[0].strip())
            b = float(partes[1].strip())
            return operacoes[op](a, b)

    raise ValueError("Operação inválida. Use +, -, * ou /.")

def main():
    print("=== Calculadora ===")
    print("Formato: número operador número (ex: 10 + 5)")
    print("Digite 'sair' para encerrar.\n")

    while True:
        entrada = input(">> ").strip()

        if entrada.lower() == 'sair':
            print("Encerrando calculadora.")
            break

        try:
            resultado = calcular(entrada)
            if resultado == int(resultado):
                print(f"Resultado: {int(resultado)}\n")
            else:
                print(f"Resultado: {resultado:.4f}\n")
        except ValueError as e:
            print(f"Erro: {e}\n")
        except Exception:
            print("Entrada inválida. Tente novamente.\n")

if __name__ == "__main__":
    main()
