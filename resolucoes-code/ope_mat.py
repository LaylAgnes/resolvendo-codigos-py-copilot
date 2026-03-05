# Programa para realizar operações matemáticas simples entre dois números

# Solicitar os dois números
try:
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    
    # Solicitar a operação
    operacao = input("Digite a operação (+, -, *, /): ")
    
    # Realizar a operação
    if operacao == '+':
        resultado = num1 + num2
    elif operacao == '-':
        resultado = num1 - num2
    elif operacao == '*':
        resultado = num1 * num2
    elif operacao == '/':
        if num2 == 0:
            print("Erro: Divisão por zero não é permitida.")
            exit()
        resultado = num1 / num2
    else:
        print("Erro: Operação inválida.")
        exit()
    
    print(f"Resultado: {num1} {operacao} {num2} = {resultado}")
    
except ValueError:
    print("Erro: Um dos valores digitados não é um número válido.")
