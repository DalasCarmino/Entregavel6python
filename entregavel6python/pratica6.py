import re
from abc import ABC, abstractmethod


# ==============================================================================
# 1. ESTRUTURA DE CLASSES E EXCEÇÃO PERSONALIZADA
# ==============================================================================

class FormatoInvalidoError(Exception):
    """Exceção personalizada para violações de regras de negócio."""
    def __init__(self, campo: str, valor: str, mensagem: str):
        self.campo = campo
        self.valor = valor
        super().__init__(f"[{campo.upper()}] Valor '{valor}' inválido: {mensagem}")


class Conta(ABC):
    def __init__(self, numero: str, titular: str, saldo_inicial: float = 0.0):
        self._numero = numero
        self._titular = titular
        self.saldo = saldo_inicial  # Usa o setter para validação de saldo

    @property
    def numero(self) -> str:
        return self._numero

    @property
    def titular(self) -> str:
        return self._titular

    @property
    def saldo(self) -> float:
        return self._saldo

    @saldo.setter
    def saldo(self, novo_saldo: float):
        if novo_saldo < 0:
            raise ValueError(f"O saldo não pode ser negativo (Tentativa: R$ {novo_saldo:.2f}).")
        self._saldo = novo_saldo

    def depositar(self, valor: float) -> None:
        if valor <= 0:
            raise ValueError("O valor do depósito deve ser maior que zero.")
        self.saldo += valor

    @abstractmethod
    def processar_transacao(self, valor: float) -> bool:
        """Método polimórfico obrigatório."""
        pass

    def __str__(self) -> str:
        return f"Conta Nº: {self._numero:<8} | Titular: {self._titular:<15} | Saldo: R$ {self._saldo:>8.2f}"


class ContaCorrente(Conta):
    def __init__(self, numero: str, titular: str, saldo_inicial: float = 0.0, taxa_manutencao: float = 2.50):
        super().__init__(numero, titular, saldo_inicial)
        self.taxa_manutencao = taxa_manutencao

    def processar_transacao(self, valor: float) -> bool:
        """Implementação do polimorfismo: desconta o valor + taxa de manutenção."""
        custo_total = valor + self.taxa_manutencao
        if self.saldo >= custo_total:
            self.saldo -= custo_total
            return True
        return False

    def __str__(self) -> str:
        return f"[Conta Corrente] {super().__str__()} | Taxa: R$ {self.taxa_manutencao:.2f}"


class ContaPoupanca(Conta):
    def __init__(self, numero: str, titular: str, saldo_inicial: float = 0.0, rendimento: float = 0.01):
        super().__init__(numero, titular, saldo_inicial)
        self.rendimento = rendimento

    def processar_transacao(self, valor: float) -> bool:
        """Implementação do polimorfismo: desconta apenas o valor direto."""
        if self.saldo >= valor:
            self.saldo -= valor
            return True
        return False

    def aplicar_rendimento(self):
        self.saldo += self.saldo * self.rendimento

    def __str__(self) -> str:
        return f"[Conta Poupança] {super().__str__()} | Rendimento: {self.rendimento * 100:.1f}%"


class Cliente:
    def __init__(self, nome: str, cpf: str, email: str):
        self.nome = nome
        self.cpf = self._validar_cpf(cpf)
        self.email = self._validar_email(email)

    def _validar_cpf(self, cpf: str) -> str:
        if not re.match(r'^\d{3}\.\d{3}\.\d{3}-\d{2}$', cpf.strip()):
            raise FormatoInvalidoError("CPF", cpf, "Deve estar no formato 000.000.000-00.")
        return cpf.strip()

    def _validar_email(self, email: str) -> str:
        if not re.match(r'^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$', email.strip()):
            raise FormatoInvalidoError("E-mail", email, "Endereço de e-mail malformado.")
        return email.strip()

    def __str__(self) -> str:
        return f"Cliente: {self.nome:<18} | CPF: {self.cpf} | Email: {self.email}"


# ==============================================================================
# 2. BATERIA DE TESTES E DEMONSTRAÇÃO
# ==============================================================================

def executar_demonstracao():
    print("=" * 80)
    print(f"{'SUÍTE DE TESTES E DEMONSTRAÇÃO PRÁTICA':^80}")
    print("=" * 80)

    # --------------------------------------------------------------------------
    # CRIAÇÃO DE PELO MENOS 10 INSTÂNCIAS DE OBJETOS
    # --------------------------------------------------------------------------
    print("\n1. INSTANCIANDO 10+ OBJETOS DO SISTEMA")
    print("-" * 80)

    # 4 Clientes
    cliente1 = Cliente("Ana Souza", "111.222.333-44", "ana@email.com")
    cliente2 = Cliente("Bruno Lima", "222.333.444-55", "bruno@email.com")
    cliente3 = Cliente("Carla Dias", "333.444.555-66", "carla@email.com")
    cliente4 = Cliente("Diego Alves", "444.555.666-77", "diego@email.com")

    # 6 Contas (3 Correntes e 3 Poupanças)
    cc1 = ContaCorrente("CC-101", cliente1.nome, saldo_inicial=1000.00, taxa_manutencao=5.00)
    cc2 = ContaCorrente("CC-102", cliente2.nome, saldo_inicial=250.00, taxa_manutencao=3.00)
    cc3 = ContaCorrente("CC-103", cliente3.nome, saldo_inicial=50.00, taxa_manutencao=2.50)

    cp1 = ContaPoupanca("CP-201", cliente1.nome, saldo_inicial=3000.00, rendimento=0.01)
    cp2 = ContaPoupanca("CP-202", cliente2.nome, saldo_inicial=500.00, rendimento=0.015)
    cp3 = ContaPoupanca("CP-203", cliente4.nome, saldo_inicial=1500.00, rendimento=0.02)

    # Coleção de 10 objetos instanciados
    objetos_sistema = [cliente1, cliente2, cliente3, cliente4, cc1, cc2, cc3, cp1, cp2, cp3]
    print(f"Sucesso: {len(objetos_sistema)} objetos foram instanciados na memória.\n")

    # --------------------------------------------------------------------------
    # DEMONSTRAÇÃO DE POLIMORFISMO
    # --------------------------------------------------------------------------
    print("2. DEMONSTRAÇÃO DE POLIMORFISMO (Iterando sobre lista heterogênea de Contas)")
    print("-" * 80)

    # Lista contendo diferentes subclasses de Conta (ContaCorrente e ContaPoupanca)
    carteira_contas: list[Conta] = [cc1, cc2, cc3, cp1, cp2, cp3]

    valor_transacao = 100.00
    print(f"Processando pagamento de R$ {valor_transacao:.2f} em cada conta...\n")

    for conta in carteira_contas:
        saldo_anterior = conta.saldo
        # Chama a mesma interface 'processar_transacao()', mas cada classe executa sua própria regra!
        sucesso = conta.processar_transacao(valor_transacao)
        
        status = "APROVADA" if sucesso else "RECUSADA (Saldo Insuficiente)"
        print(f"{conta.numero} ({type(conta).__name__:<13}) | Saldo Ant.: R$ {saldo_anterior:>7.2f} | "
              f"Status: {status:<28} | Saldo Atual: R$ {conta.saldo:>7.2f}")

    # --------------------------------------------------------------------------
    # DEMONSTRAÇÃO DE TRATAMENTO DE EXCEÇÕES (try / except)
    # --------------------------------------------------------------------------
    print("\n3. DEMONSTRAÇÃO DE TRATAMENTO DE EXCEÇÕES PARA ENTRADAS INVÁLIDAS")
    print("-" * 80)

    # Teste A: Criar cliente com CPF inválido
    print("A) Testando validação de CPF inválido...")
    try:
        c_invalido = Cliente("Eduardo Rocha", "12345678900", "edu@email.com")
    except FormatoInvalidoError as e:
        print(f"   [EXCEÇÃO CAPTURADA] {e}")

    # Teste B: Criar cliente com E-mail inválido
    print("\nB) Testando validação de E-mail inválido...")
    try:
        c_invalido = Cliente("Fernanda Montes", "999.888.777-66", "email_invalido.com")
    except FormatoInvalidoError as e:
        print(f"   [EXCEÇÃO CAPTURADA] {e}")

    # Teste C: Atribuir saldo negativo via property setter
    print("\nC) Testando atribuição de saldo negativo...")
    try:
        cc1.saldo = -500.00
    except ValueError as e:
        print(f"   [EXCEÇÃO CAPTURADA] {e}")

    # Teste D: Depósito com valor inválido
    print("\nD) Testando depósito com valor zero/negativo...")
    try:
        cp1.depositar(-50.00)
    except ValueError as e:
        print(f"   [EXCEÇÃO CAPTURADA] {e}")

    print("\n" + "=" * 80)
    print(f"{'TODOS OS TESTES FORAM EXECUTADOS COM SUCESSO!':^80}")
    print("=" * 80)


if __name__ == "__main__":
    executar_demonstracao()

#programa
#{
#	estrutura Conta
#	{
#		cadeia numero
#		cadeia titular
#		real saldo
#		cadeia tipo // "CORRENTE" ou "POUPANCA"
#		real taxaOuRendimento
#	}
#
#	funcao logico processarTransacao(Conta &c, real valor)
#	{
#		real custoTotal = valor
#
#		// Simulação de Polimorfismo por Condicional de Tipo
#		se (c.tipo == "CORRENTE")
#		{
#			custoTotal = valor + c.taxaOuRendimento // Adiciona taxa
#		}
#
#		se (c.saldo >= custoTotal)
#		{
#			c.saldo = c.saldo - custoTotal
#			retorne verdadeiro
#		}
#		retorne falso
#	}
#
#	funcao inicio()
#	{
#		// Criação de 4 contas para demonstração
#		Conta contas[4]
#
#		contas[0].numero = "CC-101"
#		contas[0].titular = "Ana Souza"
#		contas[0].saldo = 1000.00
#		contas[0].tipo = "CORRENTE"
#		contas[0].taxaOuRendimento = 5.00
#
#		contas[1].numero = "CC-102"
#		contas[1].titular = "Bruno Lima"
#		contas[1].saldo = 50.00
#		contas[1].tipo = "CORRENTE"
#		contas[1].taxaOuRendimento = 3.00
#
#		contas[2].numero = "CP-201"
#		contas[2].titular = "Carla Dias"
#		contas[2].saldo = 3000.00
#		contas[2].tipo = "POUPANCA"
#		contas[2].taxaOuRendimento = 0.01
#
#		contas[3].numero = "CP-202"
#		contas[3].titular = "Diego Alves"
#		contas[3].saldo = 500.00
#		contas[3].tipo = "POUPANCA"
#		contas[3].taxaOuRendimento = 0.015
#
#		escreva("=== DEMONSTRAÇÃO DE TRANSAÇÕES (PORTUGOL) ===\n\n")
#
#		para (inteiro i = 0; i < 4; i++)
#		{
#			logico ok = processarTransacao(contas[i], 100.00)
#			
#			escreva("Conta: ", contas[i].numero, " (", contas[i].tipo, ") | ")
#			se (ok)
#			{
#				escreva("Transação APROVADA | Saldo: R$ ", contas[i].saldo, "\n")
#			}
#			senao
#			{
#				escreva("Transação RECUSADA | Saldo Insuficiente\n")
#			}
#		}
#	}
#}