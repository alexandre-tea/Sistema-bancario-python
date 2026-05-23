import textwrap 

def menu(): 
    menu ="""\n
    ==========MENU==========
    [1]\tDepositar
    [2]\tSacar
    [3]\tExtrato
    [4]\tCriar conta
    [5]\tLista de conta
    [6]\tSelecionar conta
    [7]\tCriar usuario
    [8]\tSair
    => """
    return input(textwrap.dedent(menu)) 

# =================== USUÁRIO =====================
def criar_usuario(usuarios):
    cpf = input("Digite o CPF: ")

    for u in usuarios:
        if u ["cpf"] == cpf:
            print("Usuário já existe")
            return
        
    nome = input("Nome: ")

    usuarios.append({"cpf":cpf, "nome": nome})

    print("Usuário criado com sucesso")

def buscar_usuario(cpf, usuarios):
    for u in usuarios:
        if u["cpf"] == cpf:
            return u
    return None

# ====================== CONTA =======================

class Conta:
    def __init__(self, usuario, saldo):
        self.usuario = usuario
        self.saldo = saldo
        self.extrato = ""
        self.saques = 0
        self.limite_saques = 3
        self.limite_por_saque = 500

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            self.extrato += f"Depósito: R$ {valor:.2f}\n"
            print("Deposito realizado com sucesso")
        else:
            print("Valor invalido")
     
    def sacar(self, valor):
        if valor <= 0:
            print("Valor invalido")

        elif self.saques >= self.limite_saques:
            print("Limite de saques atingido")

        elif valor > self.limite_por_saque:
            print(f"Limite por saque é no máximo de R$ {self.limite_por_saque:.2f}")

        elif self.saldo >= valor:
            self.saldo -= valor
            self.extrato += f"Saque: R$ {valor:.2f}\n"
            self.saques += 1
            print("Saque realizado com sucesso")

        else:
            print("Saldo insuficiente para saque")

    def mostrar_extrato(self):
        print("\n======= EXTRATO ========")

        if not self.extrato:
            print("Nenhuma movimentação")
        else:
            print(self.extrato)

        print(f"Saldo atual: R$ {self.saldo:.2f}")

# ==================== CONTA FUNÇÃOES ==========================

def criar_conta(contas, usuarios):
    cpf = input("CPF do usuario: ")
    usuario = buscar_usuario(cpf, usuarios)

    if usuario is None:
        print("Usuário não encontrado")
        return
    
    saldo = float(input("Saldo inicial: "))
    nova_conta = Conta(usuario, saldo)
    contas.append(nova_conta)

    print("Conta criada com sucesso")

def listar_contas(contas):
    if not contas:
        print("Nenhuma conta criada")
    else:
        for i, c in enumerate(contas):
            print(f"{i} - {c.usuario['nome']} | Saldo: R$ {c.saldo:.2f}")

# ======================= MAIN ======================
def main():
    
    usuarios = []
    contas = []
    conta_ativa = None
    
    while True:
        opcao = menu()

        if opcao == "1": #DEPOSITAR
            if conta_ativa is None:
                print("Selecione uma conta primeiro")
                continue

            try:
                
                valor = float(input("Valor do depósito: "))
                conta_ativa.depositar(valor) 
            except:
                print("Entrada inavlida")
   
        elif opcao == "2": #SACAR
            if conta_ativa is None:
                print("Selecione uma conta primeiro")
                continue

            try:
                valor = float(input("Informe o valor do saque: "))
                conta_ativa.sacar(valor)
            except:
                print("Entrada invalida")

        elif opcao == "3": #EXTRATO
            if conta_ativa is None:
                    print("Selecione uma conta primeiro")
            else:
                conta_ativa.mostrar_extrato()

        elif opcao == "4": #CRIAR CONTA
            criar_conta(contas, usuarios)

            

        elif opcao == "5": #LISTAR COTNTAS
            listar_contas(contas)

        elif opcao == "6": #SELECIONAR CONTA
            if not contas:
                print("Nenhuma conta disponível")
                continue
            
            listar_contas(contas)
                       
            indice = int(input("Escolha a conta: "))
            conta_ativa = contas[indice]
            
            print(f"Conta {conta_ativa.usuario['nome']} selecionada")
   
        elif opcao == "7":# CRIAR USUÁRIO
            criar_usuario(usuarios)

        elif opcao == "8": #SAIR
            break

        else:
            print("Operação invalida, por favor selecione novamente a operação desejada.")

main()
