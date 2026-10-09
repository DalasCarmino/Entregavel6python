# 1. CLASSE MÃE (Superclasse)
class Conta:
    def __init__(self, numero: str, saldo_inicial: float = 0.0):
        """Construtor da classe mãe: inicializa os atributos comuns."""
        self._numero = numero
        self._saldo = saldo_inicial

    @property
    def numero(self) -> str:
        return self._numero

    @property
    def saldo(self) -> float:
        return self._saldo

    def depositar(self, valor: float) -> None:
        """Método herdado por todas as subclasses."""
        if valor <= 0:
            raise ValueError("O valor do depósito deve ser positivo.")
        self._saldo += valor

    def __str__(self) -> str:
        return f"Conta Nº: {self._numero} | Saldo: R$ {self._saldo:.2f}"


# 2. CLASSE FILHA 1 (Subclasse de Conta)
class ContaCorrente(Conta):
    def __init__(self, numero: str, saldo_inicial: float = 0.0, limite_credito: float = 500.00):
        # O super().__init__() executa o construtor da classe Conta!
        # Isso inicializa self._numero e self._saldo sem precisar reescrever o código.
        super().__init__(numero, saldo_inicial)
        
        # Atributo exclusivo da ContaCorrente
        self.limite_credito = limite_credito

    def sacar(self, valor: float) -> bool:
        """Regra específica usando o saldo herdado + limite de crédito."""
        if valor <= (self._saldo + self.limite_credito):
            self._saldo -= valor
            return True
        return False


# 3. CLASSE FILHA 2 (Subclasse de Conta)
class ContaPoupanca(Conta):
    def __init__(self, numero: str, saldo_inicial: float = 0.0, taxa_rendimento: float = 0.005):
        # Chama novamente o construtor da classe mãe 'Conta'
        super().__init__(numero, saldo_inicial)
        
        # Atributo exclusivo da ContaPoupanca
        self.taxa_rendimento = taxa_rendimento

    def aplicar_rendimento(self) -> None:
        """Método exclusivo da ContaPoupanca."""
        self._saldo += self._saldo * self.taxa_rendimento


# --- DEMONSTRAÇÃO PRÁTICA ---
if __name__ == "__main__":
    print("=== DEMONSTRAÇÃO DE HERANÇA E super() ===\n")

    # Instanciando ContaCorrente
    cc = ContaCorrente("CC-101", saldo_inicial=200.00, limite_credito=300.00)
    
    # O método depositar() foi HERDADO da classe Conta
    cc.depositar(100.00)
    print(f"Conta Corrente após depósito: {cc}")
    print(f"Limite disponível: R$ {cc.limite_credito:.2f}")

    # Instanciando ContaPoupanca
    cp = ContaPoupanca("CP-202", saldo_inicial=1000.00, taxa_rendimento=0.01)
    
    # Executando método específico da poupança
    cp.aplicar_rendimento()
    print(f"\nConta Poupança após rendimento (1%): {cp}")


#programa
#{
#	// Estrutura Base (Classe Mãe)
#	estrutura Conta
#	{
#		cadeia numero
#		real saldo
#	}
#
#	// Estrutura Filha (Contém os campos base + campos específicos)
#	estrutura ContaCorrente
#	{
#		Conta base // "Herança" simulada por composição da base
#		real limiteCredito
#	}
#
#	// Simulação do super().__init__()
#	funcao ContaCorrente criarContaCorrente(cadeia numero, real saldoInicial, real limite)
#	{
#		ContaCorrente cc
#		// Inicializa os campos da "classe mãe"
#		cc.base.numero = numero
#		cc.base.saldo = saldoInicial
#		// Inicializa os campos específicos
#		cc.limiteCredito = limite
#		
#		retorne cc
#	}
#
#	funcao inicio()
#	{
#		ContaCorrente cc = criarContaCorrente("CC-101", 200.00, 300.00)
#		
#		escreva("=== HERANÇA SIMULADA (PORTUGOL) ===\n")
#		escreva("Número da Conta: ", cc.base.numero, "\n")
#		escreva("Saldo: R$ ", cc.base.saldo, "\n")
#		escreva("Limite de Crédito: R$ ", cc.limiteCredito, "\n")
#	}
#}