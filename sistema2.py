lista = []


def adicionar():
    alunos = int(input("Quantos alunos deseja cadastrar? "))


    for i in range (alunos):
        nome = (input("Digite seu nome: "))
        idade = int(input("Digite sua idade: "))
        nota1 = int(input("Digite sua nota 1: "))
        nota2 = int(input("Digite sua nota 2: "))

        lista.append({
        "nome" : nome,
        "idade" : idade,
        "nota1" : nota1,
        "nota2" : nota2
        })


def relatorio():
    total = 0
    tamanhoDaTurma = 0
    print("\n===== Relatorio da Turma =====")

    for aluno in lista:
        print("Aluno(a): ", aluno["nome"])  


        print("Idade: ", aluno["idade"])


        p1 = aluno["nota1"]  #lista[i]["nota1"]
        p2 = aluno["nota2"]
        mediafinal = (p1+p2)/2
        print("Media do aluno: ",mediafinal)


        if mediafinal >=5:
            print("Situacao: Aprovado(a)")
        else:
            print("Situacao: Reprovado(a)")
        print()



        
    for i in lista:
        um = i["nota1"]
        dois = i["nota2"]
        
        soma = um + dois
        total += soma
        tamanhoDaTurma += 1

    if tamanhoDaTurma == 0:
        print("Nao tem aluno na turma")
        return
    media = total/(2*tamanhoDaTurma)
    print("Media Geral da sala= ", media)


    print("========== FIM ==========")
    print()


def procurar():
    
    procura = input("Digite o nome do Aluno que deseja procurar: ")
    for aluno in lista:
        if aluno["nome"] == procura:
            print("Aluno Encontrado!")
            print()

            print("Aluno(a): ",aluno["nome"])


            print("Idade: ",aluno["idade"])


            p1 = aluno["nota1"]
            p2 = aluno["nota2"]
            mediafinal = (p1+p2)/2
            print("Media do aluno: ",mediafinal)


            if mediafinal >=5:
                print("Situacao: Aprovado(a)")
            else:
                print("Situacao: Reprovado(a)")
            print()


def escolhas():
    while True:
        print("\n================== MENU ====================")
        print("1 - Registrar Aluno")
        print("2 - Relatorio")
        print("3 - Procurar Aluno")
        print("4 - Fechar")

        escolha = input("Escolha uma opcao de 1 a 4: ")

        

        if escolha == "1":
            adicionar()
            
        elif escolha == "2":
            relatorio()
            
        elif escolha =="3": 
            procurar()

        elif escolha =="4":
            break
        else:
            print("\ninvalido!")
            

escolhas()