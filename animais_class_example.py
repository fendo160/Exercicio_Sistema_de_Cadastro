
class Animal:
    # Construtor: define as características do animal
    def __init__(self, nome, especie, idade):
        self.nome = nome
        self.especie = especie
        self.idade = idade

    # Método: comportamento do animal
    def apresentar(self):
        print(f"Meu nome é {self.nome}")
        print(f"Sou um {self.especie}")
        print(f"Tenho {self.idade} anos!")

    def emitir_som(self):
        print(f"{self.nome} está fazendo um som!")



# Criando objetos a partir da classe Animal
animal1 = Animal("Rex", "Cachorro", 5)
animal2 = Animal("Mimi", "Gato", 3)
animal3 = Animal("Dory", "Peixe", 1)


# Utilizando os métodos dos objetos
animal1.apresentar()
animal1.emitir_som()

print("----------------")

animal2.apresentar()
animal2.emitir_som()

print("----------------")

animal3.apresentar()
animal3.emitir_som()
