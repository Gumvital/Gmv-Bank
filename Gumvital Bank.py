import locale

# Configura para usar o formato de moeda brasileiro
locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')

# Variáveis principais
saldo = 0.0
depositos = []
saques = []
operacoes = []
limite_saque = 500.0
max_saques = 3

# Função para formatar valores como dinheiro
def formatar_dinheiro(valor):
    return locale.currency(valor, grouping=True)

# Funções de operação
def depositar():
    global saldo
    valor = float(input("💰 Valor do depósito: R$ "))
    if valor <= 0:
        print("❌ Depósito inválido. Valor deve ser positivo.")
    else:
        saldo += valor
        depositos.append(valor)
        operacoes.append(f"Depósito: {formatar_dinheiro(valor)}")
        print(f"✅ Depósito realizado: {formatar_dinheiro(valor)}")

def sacar():
    global saldo
    if len(saques) >= max_saques:
        print("❌ Limite de saques atingido.")
        return
    valor = float(input("💸 Valor do saque: R$ "))
    if valor <= 0:
        print("❌ Saque inválido. Valor deve ser positivo.")
    elif valor > limite_saque:
        print(f"❌ Saque excede o limite de {formatar_dinheiro(limite_saque)} por operação.")
    elif valor > saldo:
        print("❌ Saldo insuficiente para saque.")
    else:
        saldo -= valor
        saques.append(valor)
        operacoes.append(f"Saque: {formatar_dinheiro(valor)}")
        print(f"✅ Saque realizado: {formatar_dinheiro(valor)}")

def ver_extrato():
    print("\n📄 Extrato da Conta - Gumvital Bank")
    if not operacoes:
        print("Nenhuma operação realizada.")
    else:
        for op in operacoes:
            print(op)
    print(f"\n💰 Saldo atual: {formatar_dinheiro(saldo)}")

def sair():
    print("\n🔒 Encerrando sistema...")
    print("\n📄 Extrato Final - Gumvital Bank")
    for op in operacoes:
        print(op)
    print(f"\n💰 Saldo final: {formatar_dinheiro(saldo)}")
    print("👋 Obrigado por usar o Gumvital Bank!")
    exit()

# Dicionário que simula o switch
acoes = {
    "A": depositar,
    "B": sacar,
    "C": ver_extrato,
    "D": sair
}

# Loop principal com menu estilizado
while True:
    print("\n" + "="*40)
    print("🟢 Bem-vindo ao Gumvital Bank 🟢".center(40))
    print("="*40)
    print("Selecione uma opção:")
    print("🅐 - Depositar")
    print("🅑 - Sacar")
    print("🅒 - Ver Extrato")
    print("🅓 - Sair")
    print("="*40)
    opcao = input("👉 Sua escolha: ").upper()

    acao = acoes.get(opcao)
    if acao:
        acao()
    else:
        print("❌ Opção inválida. Tente novamente.")