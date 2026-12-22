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


    def login(self):
        True_password = self.senha
        password = input("insira a senha: ")
        if password == True_password:

            print("\nSenha Correta")
            print("\n=========================")
            print("Nome: ", self.nome)
            print("Senha: ", self.senha)
            print("Saldo: ", self.saldo)

        else: 
             print("\nSenha Errada")



    
    def depositar(self,valor):
         self.saldo += valor 
         print("Novo saldo: ", {self.saldo}, "R$")

    




def MostrarClientes():
     for user in usuarios:
          user.mostrar_dados()

def CriarCliente():
    print("")
    

    while True:
        name = input("Digite o usuario: ")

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
   

        else:
            senhaa = input("Digite uma senha: ")

            new_User = cliente(name, senhaa, 0)

            usuarios.append(new_User)

            print("\nNovo usuario Registrado")
            break
                 

def logar():
    usuario_inserido = input("insira seu usuario:")
    for user in usuarios:
         if user.nome == usuario_inserido:
              user.login()
    #perguntar pro vitu se isso faz sentido, ou eu deveria fazer isso dentro do proprio objeto/class
    




while True:
        print("\n================= MENU =================")
        print("\n1 - Criar Cliente")
        print("2 - Login")
        print("3 - Ver users")
        print("5 - Sair")

        escolha = input("Escolha uma opcao de 1 a 5: ")

        if escolha == "1":
            CriarCliente()

        elif escolha == "2":
            logar()

        elif escolha == "3":
             MostrarClientes()
        # elif escolha == "1":
        elif escolha == "5":
            break
        else:
            print("\ninvalido!")