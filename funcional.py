#why the fuck did you freeze?
from collections import namedtuple
from functools import reduce

ALIQUOTA_PADRAO = 0.25
ALIQUOTAS = {"cesta_basica": 0.0, "reduzido": 0.10, "padrao": 0.25}
Item = namedtuple("Item", ["nome", "preco", "categoria", "quantidade"], defaults=[1])

def aliquota(categoria):
    if categoria not in ALIQUOTAS:
        raise ValueError
    else:
        return ALIQUOTAS[categoria]

def imposto_item(item):
    return round(round(item.preco * aliquota(item.categoria), 2) * item.quantidade, 2)

def total_impostos(itens):
    return sum(map(imposto_item, itens))

def total_compra(itens):
    total_sem_imposto = sum(map(lambda i: i.preco * i.quantidade, itens))
    return  total_sem_imposto + total_impostos(itens)

def filtrar_por_categoria(itens, categoria):
    filtrados = list(filter(lambda i: i.categoria == categoria, itens))
    return filtrados

def ordenar_por_preco(itens, decrescente=False):
    ordenados = list(sorted(itens, key=lambda i: i.preco, reverse=decrescente))
    return ordenados

def economia_total(itens):
    #round(preco × ALIQUOTA_PADRAO, 2) × quantidade − total_impostos()
    padrao_por_item = sum(map(lambda i: round(i.preco * ALIQUOTA_PADRAO, 2) * i.quantidade, itens)) 
    return padrao_por_item - total_impostos(itens)

def criar_calculadora(aliquota_padrao):
    if aliquota_padrao <= 0.0:
        raise ValueError
    
    def calcular(item):

        cal_aliquotas = {"cesta_basica": 0.0, "reduzido": aliquota_padrao * 0.40, "padrao": aliquota_padrao}
        def cal_aliquota(categoria):
            if categoria not in cal_aliquotas:
                raise ValueError
            else:
                return cal_aliquotas[categoria]

        return round(round(item.preco * cal_aliquota(item.categoria), 2) * item.quantidade, 2)
    
    return calcular

def compor(*funcoes):
    return reduce(lambda acc, f: lambda x: acc(f(x)), funcoes, lambda x: x)

def gerar_relatorio(itens):
    relatorio = {
        "por_categoria": {
            "cesta_basica": total_compra(filtrar_por_categoria(itens, "cesta_basica")),
            "reduzido": total_compra(filtrar_por_categoria(itens, "reduzido")),
            "padrao": total_compra(filtrar_por_categoria(itens, "padrao"))
        }, 
        "total_impostos": total_impostos(itens),
        "total": total_compra(itens),
        "economia": economia_total(itens)
    }
    return relatorio
