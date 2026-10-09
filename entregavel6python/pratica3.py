import re

class ContaCorrente:
    def __init__(self, titular: str, email: str, saldo_inicial: float = 0.0):
        # O uso das propriedades (sem underline) no __init__ garante
        # que as validações do setter sejam executadas já na criação do objeto!
        self.titular = titular
        self.email = email
        self.saldo = saldo_inicial

    # --- PROPRIEDADE: TITULAR ---
    @property
    def titular(self) -> str:
        return self._titular

    @titular.setter
    def titular(self, novo_nome: str):
        if not novo_nome or not novo_nome.strip():
            raise ValueError("O nome do titular não pode estar em branco.")
        self._titular = novo_nome.strip()

    # --- PROPRIEDADE: E-MAIL (Com validação por Regex) ---
    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, novo_email: str):
        padrao = r'^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$'
        if not re.match(padrao, novo_email.strip()):
            raise ValueError(f"E-mail inválido: '{novo_email}'. Forneça um formato válido (ex: usuario@dominio.com).")
        self._email = novo_email.strip()

    # --- PROPRIEDADE: SALDO (Garante que não fique negativo) ---
    @property
    def saldo(self) -> float:
        return self._saldo

    @saldo.setter
    def saldo(self, novo_saldo: float):
        if novo_saldo < 0:
            raise ValueError(f"Operação cancelada: O saldo não pode ser negativo (Tentativa: R$ {novo_saldo:.2f}).")
        self._saldo = novo_saldo

    def __str__(self) -> str:
        return f"Titular: {self.titular} | E-mail: {self.email} | Saldo: R$ {self.saldo:.2f}"


# --- DEMONSTRAÇÃO PRÁTICA ---
if __name__ == "__main__":
    print("=== TESTE DE ENCAPSULAMENTO COM @property ===\n")

    try:
        # 1. Criando conta com dados válidos
        conta = ContaCorrente("Lucas Silva", "lucas@email.com", 500.00)
        print("-> Conta criada com sucesso:")
        print(conta)

        # 2. Alterando saldo com valor válido através do setter
        print("\n-> Realizando depósito de R$ 200.00...")
        conta.saldo += 200.00  # Executa o setter de saldo
        print(f"Novo saldo: R$ {conta.saldo:.2f}")

        # 3. Tentativa de atribuir um saldo negativo (Dispara ValueError)
        print("\n-> Tentando definir saldo negativo (-100.00)...")
        conta.saldo = -100.00

    except ValueError as erro:
        print(f"[ERRO CAPTURADO] {erro}")

    try:
        # 4. Tentativa de atribuir e-mail inválido (Dispara ValueError)
        print("\n-> Tentando atualizar para e-mail inválido ('lucas.email.com')...")
        conta.email = "lucas.email.com"

    except ValueError as erro:
        print(f"[ERRO CAPTURADO] {erro}")

    print("\n--- Estado Final do Objeto (Permanece Válido) ---")
    print(conta)


#programa
#{
#	// Estrutura com atributos "protegidos"
#	estrutura Conta
#	{
#		cadeia titular
#		real saldo
#	}
#
#	// Funcao Setter para Saldo (Valida saldo negativo)
#	funcao logico definirSaldo(Conta &c, real novoSaldo)
#	{
#		se (novoSaldo < 0)
#		{
#			escreva("[ERRO] O saldo não pode ser negativo!\n")
#			retorne falso
#		}
#		
#		c.saldo = novoSaldo
#		retorne verdadeiro
#	}
#
#	// Funcao Getter para Saldo
#	funcao real obterSaldo(Conta c)
#	{
#		retorne c.saldo
#	}
#
#	funcao inicio()
#	{
#		Conta minhaConta
#		minhaConta.titular = "Lucas Silva"
#		
#		escreva("=== ENCAPSULAMENTO MANUAL (PORTUGOL) ===\n\n")
#
#		// Tentativa válida
#		se (definirSaldo(minhaConta, 350.00))
#		{
#			escreva("Saldo atualizado para: R$ ", obterSaldo(minhaConta), "\n")
#		}
#
#		// Tentativa inválida
#		definirSaldo(minhaConta, -50.00)
#	}
#}