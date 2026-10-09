class Produto:
    def __init__(self, nome: str, preco: float, categoria: str):
        self.nome = nome
        self.preco = preco
        self.categoria = categoria

    # 1. Representação Amigável (para o usuário)
    def __str__(self) -> str:
        return f"{self.nome} ({self.categoria}) - R$ {self.preco:.2f}"

    # 2. Representação Técnica (para o desenvolvedor)
    def __repr__(self) -> str:
        return f"Produto(nome='{self.nome}', preco={self.preco}, categoria='{self.categoria}')"

    # 3. Igualdade (Dois produtos são iguais se tiverem o mesmo nome e preço)
    def __eq__(self, outro) -> bool:
        if not isinstance(outro, Produto):
            return False
        return self.nome.lower() == outro.nome.lower() and self.preco == outro.preco

    # 4. Comparação 'Menor Que' (Ordenação por preço crescente)
    def __lt__(self, outro) -> bool:
        if not isinstance(outro, Produto):
            return NotImplemented
        return self.preco < outro.preco


# --- DEMONSTRAÇÃO PRÁTICA ---
if __name__ == "__main__":
    print("=== DEMONSTRAÇÃO DOS MÉTODOS ESPEICIAIS (DUNDER) ===\n")

    # Instanciando produtos
    p1 = Produto("Teclado", 150.00, "Periféricos")
    p2 = Produto("Mouse", 80.00, "Periféricos")
    p3 = Produto("Teclado", 150.00, "Periféricos")
    p4 = Produto("Monitor", 900.00, "Monitores")

    # 1. Testando __str__ e __repr__
    print("--- Exibição com __str__ (Amigável) ---")
    print(p1)  # Invoca p1.__str__()

    print("\n--- Exibição com __repr__ (Técnica) ---")
    print(repr(p1))  # Invoca p1.__repr__()

    # 2. Testando __eq__ (Igualdade com ==)
    print("\n--- Comparação de Igualdade (__eq__) ---")
    print(f"p1 == p3? {p1 == p3}")  # True (mesmo nome e preço)
    print(f"p1 == p2? {p1 == p2}")  # False

    # 3. Testando __lt__ (Ordenação nativa com sorted())
    print("\n--- Ordenação Automática por Preço (__lt__) ---")
    catalogo = [p1, p2, p4]
    
    # Graças ao __lt__, a função sorted() sabe exatamente como comparar os objetos!
    catalogo_ordenado = sorted(catalogo)

    for prod in catalogo_ordenado:
        print(prod)


#programa
#{
#	estrutura Produto
#	{
#		cadeia nome
#		real preco
#		cadeia categoria
#	}
#
#	// Simulação do __str__
#	funcao cadeia produtoParaTexto(Produto p)
#	{
#		retorne p.nome + " (" + p.categoria + ") - R$ " + p.preco
#	}
#
#	// Simulação do __eq__
#	funcao logico produtosSaoIguais(Produto p1, Produto p2)
#	{
#		se (p1.nome == p2.nome e p1.preco == p2.preco)
#		{
#			retorne verdadeiro
#		}
#		retorne falso
#	}
#
#	// Simulação do __lt__
#	funcao logico produtoEhMenor(Produto p1, Produto p2)
#	{
#		retorne p1.preco < p2.preco
#	}
#
#	funcao inicio()
#	{
#		Produto p1
#		p1.nome = "Teclado"
#		p1.preco = 150.00
#		p1.categoria = "Periféricos"
#
#		Produto p2
#		p2.nome = "Mouse"
#		p2.preco = 80.00
#		p2.categoria = "Periféricos"
#
#		escreva("=== MÉTODOS ESPECIAIS SIMULADOS (PORTUGOL) ===\n\n")
#		escreva(produtoParaTexto(p1), "\n")
#		
#		se (produtoEhMenor(p2, p1))
#		{
#			escreva("O produto '", p2.nome, "' é mais barato que '", p1.nome, "'.\n")
#		}
#	}
#}