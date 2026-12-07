# Encapsulamento: proteger os dados do objeto e controlar como eles são usados.
class ContaBancaria:
    def __init__(self, titular, saldo):
        # Atributo público: pode ser acessado diretamente pelo objeto.
        self.titular = titular
        # Um "_" no início indica que o atributo deve ser usado internamente.
        # É uma convenção: o Python não impede o acesso direto.
        self._saldo = saldo
        # Dois "__" fazem o Python alterar o nome do atributo internamente.
        self.__senha = "1234"
    
    def depositar(self, valor):
        # Um método pode validar os dados antes de alterar o saldo.
        if valor <= 0:
            raise ValueError("Valor inválido")
        self._saldo += valor
        # Getter ("get"): método usado para consultar o valor de um atributo.
    def get_saldo(self):
        return self._saldo

    # Setter ("set"): método usado para alterar o valor de um atributo.
    # Assim, podemos verificar se o novo valor é permitido antes de salvá-lo.
    def set_saldo(self, novo_saldo):
        if novo_saldo < 0:
            raise ValueError("O saldo não pode ser negativo")
        self._saldo = novo_saldo

# Criamos um objeto ContaBancaria com titular e saldo iniciais.
conta = ContaBancaria("Ana", 1000)
print(conta.titular)
print(conta.get_saldo())
# Atributo público: Ana
# Usamos o getter para consultar: 1000
# Usamos o setter para mudar o saldo; a validação impede valores negativos.
conta.set_saldo(1200)
print(conta.get_saldo())
# 1200
# Também podemos alterar o saldo por uma ação da conta, como um depósito.
conta.depositar(300)
print(conta.get_saldo())
# 1500
# O acesso direto funciona, mas não é recomendado para atributos internos.
print(conta._saldo)
# 1500 (evite; prefira get_saldo())
# print(conta.__senha)
# AttributeError: o nome foi alterado pelo Python.
# Name mangling: demonstra o nome alterado pelo Python; não use assim no código.
print(conta._ContaBancaria__senha) # 1234 (má prática)