menu = """
[d] Depositar
[s] Sacar
[e] Extrato
[u] Criar usuário (cliente)
[n] Criar conta corrente
[l] Listar contas
[q] Sair

=> """

saldo = 1000.0
limite = 500.0
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

usuarios = []
contas = []

def depositar(saldo: float, valor: float, extrato: str, /):
    """positional only"""
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
    else:
        print("Operação falhou! O valor informado é inválido.")
    return saldo, extrato

def sacar(*, saldo: float, valor: float, extrato: str, limite: float,
          numero_saques: int, limite_saques: int):
    """keyword only"""
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        print("Operação falhou! Você não tem saldo suficiente.")
    elif excedeu_limite:
        print("Operação falhou! O valor do saque excede o limite.")
    elif excedeu_saques:
        print("Operação falhou! Número máximo de saques excedido.")
    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
    else:
        print("Operação falhou! O valor informado é inválido.")
    return saldo, extrato, numero_saques

def exibir_extrato(saldo: float, /, *, extrato: str):
    """positional only + keyword only"""
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato, end="")
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("=========================================")

def filtrar_usuario(cpf: str, usuarios: list[dict]) -> dict | None:
    for u in usuarios:
        if u["cpf"] == cpf:
            return u
    return None

def criar_usuario(nome: str, data_nascimento: str, cpf: str, endereco: str):
    """
    Usuário: nome, data_nascimento, cpf (apenas dígitos), endereco
    endereco é string no formato: 'logradouro, nro - bairro - cidade/UF'
    """
    if filtrar_usuario(cpf, usuarios):
        print("Operação falhou! Já existe usuário com este CPF.")
        return

    usuario = {
        "nome": nome.strip(),
        "data_nascimento": data_nascimento.strip(),
        "cpf": cpf,
        "endereco": endereco.strip(),
    }
    usuarios.append(usuario)
    print("✅ Usuário criado com sucesso!")

def criar_conta(cpf: str):
    """
    Conta: agencia fixa '0001', numero_conta sequencial iniciando em 1, e vínculo com usuário.
    Um usuário pode ter várias contas; uma conta pertence a apenas um usuário.
    """
    usuario = filtrar_usuario(cpf, usuarios)
    if not usuario:
        print("Operação falhou! Usuário não encontrado pelo CPF.")
        return

    numero_conta = len(contas) + 1
    conta = {
        "agencia": "0001",
        "numero_conta": numero_conta,
        "usuario": usuario,
    }
    contas.append(conta)
    print(f"✅ Conta criada! Agência 0001 • Número {numero_conta}")

def listar_contas():
    if not contas:
        print("Nenhuma conta cadastrada.")
        return
    print("\n========== CONTAS ==========")
    for c in contas:
        u = c["usuario"]
        print(f"Agência: {c['agencia']}  |  Número: {c['numero_conta']}  |  Titular: {u['nome']} (CPF: {u['cpf']})")
    print("============================\n")

while True:
    opcao = input(menu).strip().lower()

    if opcao == "d":
        valor = float(input("Informe o valor do depósito: "))
        saldo, extrato = depositar(saldo, valor, extrato)

    elif opcao == "s":
        valor = float(input("Informe o valor do saque: "))
        saldo, extrato, numero_saques = sacar(
            saldo=saldo,
            valor=valor,
            extrato=extrato,
            limite=limite,
            numero_saques=numero_saques,
            limite_saques=LIMITE_SAQUES,
        )

    elif opcao == "e":
        exibir_extrato(saldo, extrato=extrato)

    elif opcao == "u":
        nome = input("Nome: ")
        data_nascimento = input("Data de nascimento (dd/mm/aaaa): ")
        cpf = input("CPF (somente números ou com máscara): ")
        endereco = input("Endereço (logradouro, nro - bairro - cidade/UF): ")
        criar_usuario(nome, data_nascimento, cpf, endereco)

    elif opcao == "n":
        cpf = input("Informe o CPF do usuário para vincular a conta: ")
        criar_conta(cpf)

    elif opcao == "l":
        listar_contas()

    elif opcao == "q":
        print("Saindo...")
        break

    else:
        print("Operação inválida, por favor selecione novamente.")
