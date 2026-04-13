# pesquisa_atendimento.py
# Pesquisa de satisfação de clientes
# Feito por: Geovana Bertolazzi

# Controle das respostas
excelente = 0
ruim = 0

print("=== Pesquisa de Atendimento - TudoWeb ===")

try:
    # Pesquisa com 50 pessoas
    for i in range(1, 51):
        print(f"\nEntrevistado {i}")

        # Validação do nome
        while True:
            nome = input("Digite o nome: ")
            if nome.replace(" ", "").isalpha():
                break
            else:
                print("Nome inválido! Use apenas letras.")

        # Validação da idade
        while True:
            try:
                idade = int(input("Digite a idade: "))
                if idade > 0:
                    break
                else:
                    print("Idade deve ser maior que zero.")
            except ValueError:
                print("Digite apenas números para a idade.")

        print("Pesquisa de opinião sobre o atendimento:")
        print("1 - EXCELENTE")
        print("2 - BOM")
        print("3 - RUIM")

        # Validação da opinião
        while True:
            try:
                opiniao = int(input("Digite a opção (1, 2 ou 3): "))
                if opiniao in [1, 2, 3]:
                    break
                else:
                    print("Opção inválida! Digite 1, 2 ou 3.")
            except ValueError:
                print("Digite apenas números (1, 2 ou 3).")

        # Estrutura de decisão
        if opiniao == 1:
            excelente += 1
        elif opiniao == 3:
            ruim += 1

# Saída
    print("\n=== RESULTADO DA PESQUISA ===")
    print(f"Quantidade de respostas EXCELENTE: {excelente}")
    print(f"Quantidade de respostas RUIM: {ruim}")
    print("Obrigado pela participação!")

except Exception:
    print("Ocorreu um erro inesperado.")
