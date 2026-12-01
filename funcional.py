#why the fuck did you freeze?
from collections import namedtuple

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