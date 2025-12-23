def main():

    menu =  """
            [d] Depositar
            [s] Sacar
            [e] Extrato
            [q] Sair

            """
    
    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0

    limite_saques = 3

    while True:
        opcao = input(menu).lower()

        if opcao == "d":
            print("Depósito")
            valor = float(input("Insira o valor do depósito: "))
            while (valor <= 0):
                valor = float(input("Insira um valor maior do que 0"))
            saldo += valor
            extrato += f"Deposito de R${valor: .2f}\n"
        
        elif opcao == "s":
            if limite <= 0:
                print("Sem limite para o saque")
                
            valor = float(input("Qual o valor que voce gostaria de sacar?"))

            if valor < saldo and valor < limite and limite_saques > 0:
                saldo -= valor
                extrato += f"Saque de R${valor: .2f}\n"
                limite_saques -= 1
                print("Saque realizado com sucesso")
            
            elif valor > saldo:
                print("Valor maior do que o saldo")
                
            
            elif valor > limite:
                print("Valor solicitado para saque maior do que o limite disponivel")
                
            elif limite_saques <= 0:
                print("Numero de saques diarios excedidos")
                

        elif opcao == "e":
            print("Extrato\n")
            print(extrato)
            print(f"\n SALDO: {saldo}")

        elif opcao == "q":
            print("Saindo...")
            break
        
        else:
            print("Opcao invalida")


if __name__ == "__main__":
    main()