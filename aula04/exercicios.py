"""Aula 04 - Por que ordenar?

NAO mude o nome deste arquivo nem a assinatura das funcoes.
Escreva sua solucao no lugar do 'pass'.

Hoje voce NAO escreve algoritmo de ordenacao. Use sorted(lista), que
devolve uma lista nova e ordenada sem mexer na original. Evite lista.sort(),
que altera a lista de quem chamou a funcao.
"""


def custo_binaria(n):
    """PRONTA. Nao mexa.
    Pior caso da busca binaria numa lista de n elementos.
    E a quantas_divisoes da aula passada mais 1."""
    divisoes = 0
    while n > 1:
        n = n // 2
        divisoes = divisoes + 1
    return divisoes + 1


import math

def tem_repetido_ordenando(lista):
    """Devolve (True, comparacoes) ou (False, comparacoes)."""
    copia = sorted(lista)
    comparacoes = 0
    
    for i in range(len(copia) - 1):
        comparacoes += 1
        # Comparamos apenas os vizinhos
        if copia[i] == copia[i + 1]:
            return True, comparacoes
            
    return False, comparacoes


def mediana(lista):
    """Valor do meio da lista ordenada."""
    if not lista:
        return None
        
    copia = sorted(lista)
    tamanho = len(copia)
    meio = tamanho // 2
    
    # Se o tamanho for ímpar, pegamos exatamente o do meio
    if tamanho % 2 != 0:
        return copia[meio]
    # Se for par, fazemos a média dos dois valores centrais
    else:
        return (copia[meio - 1] + copia[meio]) / 2


def buscas_para_compensar(n, custo_ordenar):
    """Menor numero de buscas k tal que ordenar sai estritamente mais barato."""
    if n <= 0:
        return -1
        
    custo_binaria = math.log2(n)
    
    # Se a busca sequencial (n) for mais rápida ou igual à binária, nunca vai compensar
    if n <= custo_binaria:
        return -1
        
    # A fórmula matemática vem de: custo_ordenar + k * custo_binaria < k * n
    # Isolando o 'k': custo_ordenar < k * (n - custo_binaria)
    limite = custo_ordenar / (n - custo_binaria)
    
    # Queremos o próximo número inteiro maior que o limite
    k = int(limite) + 1
    
    return k


def menor_diferenca(lista):
    """Menor diferenca, em valor absoluto, entre quaisquer dois elementos."""
    if len(lista) < 2:
        return None
        
    # Ordenar a lista é o segredo para não dar erro de tempo!
    # Assim, as menores diferenças estarão sempre entre números vizinhos.
    copia = sorted(lista)
    menor_dif = float('inf') # Começamos com "infinito" para garantir
    
    for i in range(len(copia) - 1):
        diferenca = copia[i + 1] - copia[i]
        
        if diferenca < menor_dif:
            menor_dif = diferenca
            
    return menor_dif