# 1 - Criar um código que faça uma calculadora que tenha as operações básicas(+,-,*,/).

def calculadora():
    while True:
        
        
        num1 = float(input("Digite o primeiro número: "))
        operador = input("Digite o operador (+, -, *, /): ")
        num2 = float(input("Digite o segundo número: "))

        if operador == "+":
            resultado = num1 + num2
        elif operador == "-":
            resultado = num1 - num2
        elif operador == "*":
            resultado = num1 * num2
        elif operador == "/":
            if num2 == 0:
                print("Erro: divisão por zero!")
                continue
            resultado = num1 / num2
        else:
            print("Operador inválido!")
            continue

        print(f"Resultado: {resultado}")

        continuar = input("\nDeseja fazer outra operação? (s/n): ").lower()
        if continuar != "s":
            print("Encerrando a calculadora.")
            break


calculadora()
