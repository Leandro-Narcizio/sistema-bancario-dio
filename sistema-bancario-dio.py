
LIMITE_SAQUE = 500
MAX_SAQUES = 3

saldo = 0.0
saques_realizados = 0
historico = []


def depositar(saldo, valor, historico):
    if valor <= 0:
        print("Valor inválido para depósito.")
        return saldo, historico

    saldo += valor
    historico.append(f"Depósito: R$ {valor:.2f}")
    print(f"Depósito de R$ {valor:.2f} realizado com sucesso.")
    return saldo, historico


def sacar(saldo, valor, historico, saques_realizados):
    if valor <= 0:
        print("Valor inválido para saque.")
    elif valor > LIMITE_SAQUE:
        print(
            f"Saque não permitido. Limite máximo é de R$ {LIMITE_SAQUE:.2f}.")
    elif saques_realizados >= MAX_SAQUES:
        print("Limite diário de saques atingido.")
    elif valor > saldo:
        print("Saldo insuficiente.")
    else:
        saldo -= valor
        saques_realizados += 1
        historico.append(f"Saque: R$ {valor:.2f}")
        print(f"Saque de R$ {valor:.2f} realizado com sucesso.")
    return saldo, historico, saques_realizados


def mostrar_extrato(cliente, saldo, historico):
    print("\n📑 ====== EXTRATO ======")
    print(f"Cliente: {cliente}")
    if not historico:
        print("Nenhuma movimentação registrada.")
    else:
        for item in historico:
            print(item)
    print(f"\nSaldo atual: R$ {saldo:.2f}")
    print("========================")


cliente = input("Informe seu nome: ").strip().title()

while True:
    print("\nEscolha uma operação:")
    opcao = input(
        "[d] Depositar | [s] Sacar | [e] Extrato | [q] Sair\n> ").lower()

    if opcao == "d":
        try:
            valor = float(input("Informe o valor do depósito: R$ "))
            saldo, historico = depositar(saldo, valor, historico)
        except ValueError:
            print("Digite um valor numérico válido.")

    elif opcao == "s":
        try:
            valor = float(input("Informe o valor do saque: R$ "))
            saldo, historico, saques_realizados = sacar(
                saldo, valor, historico, saques_realizados)
        except ValueError:
            print("Digite um valor numérico válido.")

    elif opcao == "e":
        mostrar_extrato(cliente, saldo, historico)

    elif opcao == "q":
        print("Obrigado por usar nosso sistema.")
        break

    else:
        print("Opção inválida. Tente novamente.")
