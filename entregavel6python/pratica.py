from abc import ABC, abstractmethod


# 1. CLASSE ABSTRATA BASE
class Conta(ABC):
    def __init__(self, numero: str, saldo_inicial: float = 0.0):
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
        """
        Método abstrato: deve ser implementado pelas subclasses com
        suas respectivas regras de negócio de cobrança/desconto.
        """
        pass


# 2. SUBCLASSE CONCRETA: Conta Corrente
class ContaCorrente(Conta):
    def __init__(self, numero: str, saldo_inicial: float = 0.0, taxa_manutencao: float = 2.50):
        super().__init__(numero, saldo_inicial)
        self.taxa_manutencao = taxa_manutencao

    def processar_pagamento(self, valor: float) -> bool:
        total_debitar = valor + self.taxa_manutencao
        if self._saldo >= total_debitar:
            self._saldo -= total_debitar
            return True
        return False


# 3. SUBCLASSE CONCRETA: Conta Poupança
class ContaPoupanca(Conta):
    def __init__(self, numero: str, saldo_inicial: float = 0.0, rendimento: float = 0.005):
        super().__init__(numero, saldo_inicial)
        self.rendimento = rendimento

    def processar_pagamento(self, valor: float) -> bool:
        # Poupança não cobra taxa no pagamento simples
        if self._saldo >= valor:
            self._saldo -= valor
            return True
        return False

    def aplicar_rendimento((self)) -> None:
        """Regra de negócio exclusiva da Conta Poupança."""
        self._saldo += self._saldo * self.rendimento


# 4. CLASSE CLIENTE (Agregação/Composição)
class Cliente:
    def __init__(self, nome: str, cpf: str):
        self.nome = nome
        self.cpf = cpf
        self.contas: list[Conta] = []

    def adicionar_conta(self, conta: Conta) -> None:
        self.contas.append(conta)

    def saldo_total(self) -> float:
        return sum(c.saldo for c in self.contas)


# --- DEMONSTRAÇÃO PRÁTICA ---
if __name__ == "__main__":
    print("=== MODELAGEM DE CLASSES E POLIMORFISMO ===\n")

    # Instanciando Cliente
    cliente = Cliente("Maria Silva", "123.456.789-00")

    # Instanciando os tipos específicos de Conta
    cc = ContaCorrente(numero="CC-1001", saldo_inicial=500.00, taxa_manutencao=3.00)
    cp = ContaPoupanca(numero="CP-2001", saldo_inicial=1000.00)

    cliente.adicionar_conta(cc)
    cliente.adicionar_conta(cp)

    print(f"Titular: {cliente.nome} | Saldo Inicial Total: R$ {cliente.saldo_total():.2f}\n")

    # Processando pagamentos usando Polimorfismo
    compras = [100.00, 200.00]
    
    print("-> Executando pagamentos...")
    print(f"Pagamento de R$ 100.00 na CC: {'Sucesso' if cc.processar_pagamento(100.00) else 'Saldo Insuficiente'}")
    print(f"Pagamento de R$ 200.00 na CP: {'Sucesso' if cp.processar_pagamento(200.00) else 'Saldo Insuficiente'}")

    # Aplicando rendimento da Poupança
    cp.aplicar_rendimento()

    print("\n--- SALDOS ATUALIZADOS ---")
    print(f"Conta Corrente ({cc.numero}): R$ {cc.saldo:.2f} (Taxa cobrada: R$ 3.00)")
    print(f"Conta Poupança ({cp.numero}): R$ {cp.saldo:.2f} (Com rendimento aplicado)")
    print(f"Saldo Geral do Cliente: R$ {cliente.saldo_total():.2f}")


#programa
#{
#	// Estrutura para representar a conta
#	estrutura Conta
#	{
#		cadeia tipo          // "CORRENTE" ou "POUPANCA"
#		cadeia numero
#		real saldo
#		real taxaOuRendimento
#	}
#
#	funcao logico processarPagamento(Conta &c, real valor)
#	{
#		real valorTotal = valor
#
#		se (c.tipo == "CORRENTE")
#		{
#			valorTotal = valor + c.taxaOuRendimento // Soma taxa de manutenção
#		}
#
#		se (c.saldo >= valorTotal)
#		{
#			c.saldo = c.saldo - valorTotal
#			retorne verdadeiro
#		}
#		retorne falso
#	}
#
#	funcao inicio()
#	{
#		Conta cc
#		cc.tipo = "CORRENTE"
#		cc.numero = "CC-1001"
#		cc.saldo = 500.00
#		cc.taxaOuRendimento = 3.00
#
#		escreva("=== MODELAGEM ESTRUTURAL (PORTUGOL) ===\n")
#		escreva("Saldo inicial CC: R$ ", cc.saldo, "\n")
#
#		se (processarPagamento(cc, 100.00))
#		{
#			escreva("Pagamento efetuado com sucesso!\n")
#		}
#
#		escreva("Saldo atual CC (com taxa): R$ ", cc.saldo, "\n")
#	}
#}