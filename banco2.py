usuarios = []


class cliente:
    def __init__(self, nome, senha, saldo):
        self.nome = nome
        self.senha = senha
        self.saldo = saldo

    def mostrar_dados(self):

        print("\n=========================")
        print("Nome: ", self.nome)
        print("Senha: ", self.senha)
        print("Saldo: ", self.saldo)

    def sacar(self):
    #checa se o valor eh maior que 0
        while True: 
            print("\nSaldo: ", self.saldo)
            try:
                valor = float(input("\ninsira o valor que deseja Sacar: "))
                if valor > 0:

                    #checa pra ver se o o saldo eh menor igual ao saldo e saca o dinheiro
                    while True:
                        if self.saldo >= valor:
                            self.saldo -= valor
                            break
                        elif self.saldo < valor:
                            print("\nSaldo insuficiente!")
                            break

                    break
                    
                    

                else:
                    print("\nValor invalido!")
                    break

            except ValueError: #isso daqui ta nojento ????????????
                print("\nInserir apenas numeros!")

    def depositar(self):
    #checa se o valor eh maior que 0
        while True: 
            print("\nSaldo: ", self.saldo)
            try:

                valor = float(input("\ninsira o valor que deseja Depositar: "))

                #Deposita dinheiro
                if valor > 0:
                    self.saldo += valor
                    break

                else:
                    print("\nValor invalido!")
                    break

            except ValueError:
                print("\nInserir apenas numeros!")


    def transferir(self):
        #checa se o valor eh maior que 0
        while True: 
            print("\nSaldo: ", self.saldo)
            try:
                valor = float(input("\ninsira o valor que deseja Transferir: "))
                if valor > 0:

                    #checa pra ver se o o saldo eh menor igual ao saldo e saca o dinheiro
                    while True:
                        if self.saldo >= valor:

                            
                            amigo = input("insira o username da conta que deseja transferir: ")
                            existe = False
                            for user2 in usuarios:
                                if user2.nome == amigo:
                                    existe = True
                                    print("usuario encontrado!")
                                    choice = input("deseja transferir? [s][n] ")
                                    if choice == "s":
                                        self.saldo -= valor
                                        user2.saldo += valor
                                        print("saldo Transferido com sucesso")
                                    else:
                                        print("\nOperacao cancelada")
                                        continue

                            if existe == False:
                                print("usuario nao existe")
                            
                            break

                        elif self.saldo < valor:
                            print("\nSaldo insuficiente!")
                            break

                    break
                    
                    

                else:
                    print("\nValor invalido!")

            except ValueError: #isso daqui ta nojento ????????????
                print("\nInserir apenas numeros!")





    def login(self):
        password = input("insira a senha: ")

        #acertou a senha
        if password == self.senha:


            #info
            print("\nSenha Correta")
            self.mostrar_dados()
            


            while True:
                #opcoes
                print("\n============ Opcoes =============")
                print("1 - Sacar")
                print("2 - Depositar")
                print("3 - Transferir")
                print("4 - Deslogar e Voltar ao Menu")

                print("\nSaldo: ", self.saldo)
                escolha = input("Escolha de 1 a 4: ")    #nao posso nomear aqui de escolha dnv na variavel ?????

                #Sacar
                if escolha == "1":
                    self.sacar()
                        
                #depositar
                elif escolha == "2":
                    self.depositar()
                    

                #Transferir
                elif escolha == "3":
                    self.transferir()

                #sair
                elif escolha == "4":
                    break

                #error
                else:
                    print("\ninvalido")





        #errou a senha
        else: 
             print("\nSenha Errada")



    

    




def MostrarClientes():
     for user in usuarios:
          user.mostrar_dados()

def CriarCliente():
    print("")
    

    while True:
        #primeiro parametro do objeto
        name = input("Digite o usuario: ") 


        #funcao para checar se jah existe esse user
        existe = False 
    
        for user in usuarios:
              if user.nome == name:
                   existe = True
                   break

        if existe:
            print("\n=============================================")
            print("\nEsse usuario ja existe")
            print("\n1 - Escolher um novo usuario")
            print("2 - Voltar ao menu")
            escolha = int(input("Escolha 1 ou 2: "))

            if escolha  == 1:
                 continue

            elif escolha == 2:
                 break

            else:
                 print("invalido")
   
        #continuacao dos outros parametros para entrar no objeto cliente
        else:  
            senhaa = input("Digite uma senha: ")

            new_User = cliente(name, senhaa, 0)

            usuarios.append(new_User)

            print("\nNovo usuario Registrado")
            break
                 




#perguntar pro vitu se isso faz sentido, ou eu deveria fazer isso dentro do proprio objeto/class ????????
def logar():
    usuario_inserido = input("insira seu usuario:")
    for user in usuarios:
         if user.nome == usuario_inserido:
              user.login()
    
    









while True:
        print("\n================= MENU =================")
        print("\n1 - Criar Conta")
        print("2 - Login")
        print("3 - Ver users")
        print("4 - Sair")

        escolha = input("Escolha uma opcao de 1 a 4: ")

        if escolha == "1":
            CriarCliente()

        elif escolha == "2":
            logar()

        elif escolha == "3":
            MostrarClientes()

        elif escolha == "4":
            break

        else:
            print("\ninvalido!")