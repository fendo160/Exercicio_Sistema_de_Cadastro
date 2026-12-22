
alunos = int(input("Quantos alunos deseja cadastrar? "))
lista = []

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

print("===== Relatorio da Turma =====")

for i in range (alunos):
    print("Aluno(a): ",lista[i]["nome"])


    print("Idade: ",lista[i]["idade"])


    p1 = lista[i]["nota1"]
    p2 = lista[i]["nota2"]
    mediafinal = (p1+p2)/2
    print("Media do aluno: ",mediafinal)


    if mediafinal >=5:
        print("Situacao: Aprovado(a)")
    else:
        print("Situacao: Reprovado(a)")
    print()



    
total = 0
for i in range (alunos):
    um = lista[i]["nota1"]
    dois = lista[i]["nota2"]
    
    soma = um + dois
    total += soma

media = total/(2*alunos)
print("Media Geral da sala= ", media)


print("========== FIM ==========")
print()


procura = input("Digite o nome do Aluno que deseja procurar: ")

for x in lista:
    if x["nome"] == procura:
        print("Aluno Encontrado!")
        print()

        print("Aluno(a): ",x["nome"])


        print("Idade: ",x["idade"])


        p1 = x["nota1"]
        p2 = x["nota2"]
        mediafinal = (p1+p2)/2
        print("Media do aluno: ",mediafinal)


        if mediafinal >=5:
            print("Situacao: Aprovado(a)")
        else:
            print("Situacao: Reprovado(a)")
        print()


