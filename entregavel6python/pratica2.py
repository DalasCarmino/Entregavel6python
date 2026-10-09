from abc import ABC, abstractmethod


# 1. CLASSE ABSTRATA BASE
class Conta(ABC):
    def __init__(self, numero: str, saldo_inicial: float = 0.0):
        """Construtor base: Inicializa o número da conta e o saldo."""
        self._numero = numero
        self._saldo = saldo_inicial

    @property
    def numero(self) -> str:
        return self._numero

    @property
    def saldo(self) -> float:
        return self._saldo

    def depositar(self, valor: float) -> None:
        if valor <= 0:
            raise ValueError("O valor do depósito deve ser positivo.")
        self._saldo += valor

    @abstractmethod
    def processar_pagamento(self, valor: float) -> bool:
        pass

    def __str__(self) -> str:
        """Representação amigável genérica para a classe base Conta."""
        return f"Conta Nº: {self._numero} | Saldo: R$ {self._saldo:.2f}"


# 2. SUBCLASSE CONCRETA: Conta Corrente
class ContaCorrente(Conta):
    def __init__(self, numero: str, saldo_inicial: float = 0.0, taxa_manutencao: float = 2.50):
        """Construtor: Chama o __init__ da classe pai e adiciona a taxa de manutenção."""
        super().__init__(numero, saldo_inicial)
        self.taxa_manutencao = taxa_manutencao

    def processar_pagamento(self, valor: float) -> bool:
        total = valor + self.taxa_manutencao
        if self._saldo >= total:
            self._saldo -= total
            return True
        return False

    def __str__(self) -> str:
        """Representação amigável específica para Conta Corrente."""
        return (f"[Conta Corrente] Nº: {self._numero} | "
                f"Saldo: R$ {self._saldo:.2f} | Taxa: R$ {self.taxa_manutencao:.2f}")


# 3. SUBCLASSE CONCRETA: Conta Poupança
class ContaPoupanca(Conta):
    def __init__(self, numero: str, saldo_inicial: float = 0.0, rendimento: float = 0.005):
        """Construtor: Chama o __init__ da classe pai e adiciona a taxa de rendimento."""
        super().__init__(numero, saldo_inicial)
        self.rendimento = rendimento

    def processar_pagamento(self, valor: float) -> bool:
        if self._saldo >= valor:
            self._saldo -= valor
            return True
        return False

    def __str__(self) -> str:
        """Representação amigável específica para Conta Poupança."""
        return (f"[Conta Poupança] Nº: {self._numero} | "
                f"Saldo: R$ {self._saldo:.2f} | Rendimento: {self.rendimento * 100:.1f}%")


# 4. CLASSE CLIENTE
class Cliente:
    def __init__(self, nome: str, cpf: str):
        """Construtor: Inicializa dados do cliente e a lista de contas associadas."""
        self.nome = nome
        self.cpf = cpf
        self.contas: list[Conta] = []

    def adicionar_conta(self, conta: Conta) -> None:
        self.contas.append(conta)

    def __str__(self) -> str:
        """Representação amigável formatada para o Cliente e suas contas."""
        resumo_contas = "\n  ".join([str(c) for c in self.contas]) if self.contas else "Nenhuma conta vinculada"
        return f"Cliente: {self.nome} (CPF: {self.cpf})\nContas:\n  {resumo_contas}"


# --- DEMONSTRAÇÃO PRÁTICA ---
if __name__ == "__main__":
    print("=== DEMONSTRAÇÃO DO __str__ E __init__ ===\n")

    # Instanciando objetos via __init__
    cliente1 = Cliente("Carlos Eduardo", "111.222.333-44")
    cc = ContaCorrente("CC-5001", saldo_inicial=1200.00, taxa_manutencao=4.50)
    cp = ContaPoupanca("CP-8001", saldo_inicial=3500.00, rendimento=0.008)

    # Vinculando contas ao cliente
    cliente1.adicionar_conta(cc)
    cliente1.adicionar_conta(cp)

    # Testando a exibição direta dos objetos via print() -> chama automaticamente o __str__
    print("--- Exibição Individual das Contas ---")
    print(cc)  # Imprime o retorno de ContaCorrente.__str__()
    print(cp)  # Imprime o retorno de ContaPoupanca.__str__()

    print("\n--- Exibição Completa do Cliente ---")
    print(cliente1)  # Imprime o retorno de Cliente.__str__()

#programa
#{
#	estrutura Conta
#	{
#		cadeia numero
#		real saldo
#		cadeia tipo
#	}
#
#	// Simulação do Construtor (__init__)
#	funcao Conta criarConta(cadeia numero, real saldoInicial, cadeia tipo)
#	{
#		Conta c
#		c.numero = numero
#		c.saldo = saldoInicial
#		c.tipo = tipo
#		retorne c
#	}
#
#	// Simulação do Método de Representação (__str__)
#	funcao cadeia contaParaTexto(Conta c)
#	{
#		retorne "[" + c.tipo + "] Nº: " + c.numero + " | Saldo: R$ " + c.saldo
#	}
#
#	funcao inicio()
#	{
#		// Criando objeto via função construtora
#		Conta cc = criarConta("CC-5001", 1200.00, "Conta Corrente")
#
#		escreva("=== REPRESENTAÇÃO TEXTUAL (PORTUGOL) ===\n\n")
#		
#		// Exibindo texto formatado equivalente ao __str__
#		escreva(contaParaTexto(cc), "\n")
#	}
#}