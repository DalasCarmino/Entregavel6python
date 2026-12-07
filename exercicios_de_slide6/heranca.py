class Animal:
    def __init__(self, nome):
        self.nome = nome
    
    # classe mãe
    def emitir_som(self):
        print(f"{self.nome} faz um som")

class Cachorro(Animal): # classe filha
    
    def emitir_som(self):
        print(f"{self.nome} late: Au au!")

class Gato(Animal):
    def emitir_som(self):
        print(f"{self.nome} mia: Miau!")


Animal("Genérico").emitir_som() # Genérico faz um som
Cachorro("Rex").emitir_som() # Rex late: Au au!
Gato("Mimi").emitir_som() # Mimi mia: Miau!