class ContaBancaria:

    def __init__(self, titular, saldo=0):
        self.titular = titular
        self._saldo = saldo
        self._historico = []

    @property
    def saldo(self):
        return self._saldo
    
    def depositar(self, valor):
        if valor <= 0:
            raise ValueError("Valor deve ser positivo")
        self._saldo += valor
        self._historico.append(f"+{valor}")

    def sacar(self, valor):
        if valor <= 0:
            raise ValueError("Valor deve ser positivo")
        if valor > self._saldo:
            raise ValueError("Saldo insuficiente")
        self._saldo -= valor
        self._historico.append(f"-{valor}")