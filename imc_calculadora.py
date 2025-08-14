from prettytable import PrettyTable #Necessario importar

def calcular_imc():  #calculadora do IMC
    nome = input("Digite o nome da pessoa: ")
    peso = float(input("Digite seu peso (em kg): "))
    altura = float(input("Digite sua altura (em metros): "))

    imc = peso / (altura ** 2)

    if 25 <= imc <= 29.9:
        classificacao = "Sobrepeso"
    elif imc < 18.5:
        classificacao = "Abaixo do peso"
    elif 18.5 <= imc < 25:
        classificacao = "Peso normal"
    elif imc >= 30:
        classificacao = "Obesidade"

    print(f"\n{nome}, seu IMC é: {imc:.2f}")
    print(f"Classificação: {classificacao}\n")

    # Salva no histórico em formato CSV
    with open("historico_imc.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{nome},{peso},{altura},{imc:.2f},{classificacao}\n")

def ver_historico(): # Para ver o Histórico
    try:
        with open("historico_imc.txt", "r", encoding="utf-8") as arquivo:
            linhas = [linha.strip().split(",") for linha in arquivo if linha.strip() != ""]

        if not linhas:
            print("O histórico está vazio.\n")
            return

        # Criar tabela
        tabela = PrettyTable()
        tabela.field_names = ["Nome", "Peso (kg)", "Altura (m)", "IMC", "Classificação"]
        for linha in linhas:
            tabela.add_row(linha)

        print("\n=== Histórico de Cálculos ===")
        print(tabela)

    except FileNotFoundError:
        print("Nenhum histórico encontrado. Faça um cálculo antes.\n")

def menu(): # Parte do Menu para que possa escolher oque sera feito
    while True:
        print("=== Calculadora de IMC ===")
        print("1 - Calcular IMC")
        print("2 - Ver Histórico")
        print("3 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            calcular_imc()
        elif opcao == "2":
            ver_historico()
        elif opcao == "3":
            print("Encerrando o programa. Até mais!")
            break
        else:
            print("Opção inválida! Tente novamente.\n")

# Inicia o programa
menu()