"""
Semana 2 — O carrinho de compras (Orientação a Objetos: composição)

Complete os trechos marcados com TODO.
Não altere os nomes da classe e dos métodos: a correção é automática.
"""

from produtos import ALIQUOTA_PADRAO, Produto


class Carrinho:
    """Guarda produtos e suas quantidades."""

    def __init__(self):
        # Sugestão: um dicionário  nome -> [produto, quantidade]
        self._itens = {}

    def adicionar(self, produto: Produto, quantidade: int = 1) -> None:
        """
        - TypeError se produto não for instância de Produto
        - ValueError se quantidade não for inteiro >= 1
        - Se já existir produto com o mesmo nome, soma a quantidade
        """
        if not isinstance(produto, Produto):
            raise TypeError
        else:
            if not isinstance(quantidade, int):
                raise ValueError
            elif quantidade <= 0:
                raise ValueError
            else:
                if produto.nome in self._itens:
                    self._itens[produto.nome]['quantidade'] += quantidade
                else:    
                    self._itens[produto.nome] = {'produto': produto, 'quantidade': quantidade}
        # DONE?

    def remover(self, nome: str) -> None:
        """Remove o produto inteiro. KeyError se não existir."""
        if nome not in self._itens:
            raise KeyError
        else:
            del self._itens[nome]
        #DONE

    def subtotal(self) -> float:
        """Soma de preco * quantidade (sem impostos)."""
        sub = 0
        for produtos in self._itens:
            sub += self._itens[produtos]['produto'].preco * self._itens[produtos]['quantidade']

        return sub
        # DONE?

    def total_impostos(self) -> float:
        """Soma de produto.imposto() * quantidade."""
        imp = 0
        for produtos in self._itens:
            imp += self._itens[produtos]['produto'].imposto() * self._itens[produtos]['quantidade']
        
        return imp
        # DONE?

    def total(self) -> float:
        """subtotal() + total_impostos()"""
        truetotal = self.subtotal() + self.total_impostos()
        return truetotal
        # DONE?

    def economia(self) -> float:
        """
        Quanto o consumidor pagaria A MAIS se todos os produtos
        tivessem a alíquota padrão:
            soma de round(preco * ALIQUOTA_PADRAO, 2) * quantidade
            menos total_impostos()
        """
        com_prd = 0
        for produtos in self._itens:
            com_prd += round(self._itens[produtos]['produto'].preco * ALIQUOTA_PADRAO, 2) * self._itens[produtos]['quantidade']
        
        economizado = com_prd - self.total_impostos()
        return economizado
        # DONE???

    def __len__(self) -> int:
        """Total de UNIDADES no carrinho."""
        unidades = 0
        for produtos in self._itens:
            unidades += self._itens[produtos]['quantidade']
        return unidades
        # DONE?

    def __contains__(self, nome: str) -> bool:
        """Permite: 'Arroz 5kg' in carrinho"""
        return nome in self._itens
        # DONE


if __name__ == "__main__":
    from produtos import ProdutoCestaBasica, ProdutoPadrao

    c = Carrinho()
    c.adicionar(ProdutoCestaBasica("Feijão 1kg", 8.00), 2)
    c.adicionar(ProdutoPadrao("Chocolate", 10.00))
    print("Total:", c.total())
    print("Impostos:", c.total_impostos())
    print("Economia:", c.economia())
    print(len(c))
