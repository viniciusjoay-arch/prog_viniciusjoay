"""Lista B - ordenacao, dois indices e janela, contagem por chave.

NAO mude o nome deste arquivo nem a assinatura das funcoes.
Escreva sua solucao no lugar do 'pass'.

Nos exercicios de ordenacao, NAO use sorted() nem list.sort().
Onde o enunciado pede lista nova, preserve a lista recebida.
bubble_sort e selection_sort devolvem (lista_ordenada, comparacoes, trocas),
o mesmo contrato da aula05.
"""

# ---------- Bloco 1: ordenacao ----------

def passagem_bubble(lista):
    """Uma unica passagem completa da esquerda para a direita, trocando
    vizinhos fora de ordem. Devolve uma copia; nao altera a entrada."""
    copia = lista.copy()

    for i in range(len(copia) - 1):
        if copia[i] > copia[i + 1]:
            copia[i], copia[i + 1] = copia[i + 1], copia[i]

    return copia


def bubble_sort(lista):
    """Bubble sort crescente, parando quando uma passagem nao faz troca.
    Devolve (lista_ordenada, comparacoes, trocas): conte toda comparacao
    entre vizinhos e somente as trocas que acontecerem."""
    copia = lista.copy()
    comparacoes = 0
    trocas = 0

    for i in range(len(copia)):
        houve_troca = False

        for j in range(len(copia) - 1 - i):
            comparacoes += 1

            if copia[j] > copia[j + 1]:
                copia[j], copia[j + 1] = copia[j + 1], copia[j]
                trocas += 1
                houve_troca = True

        if not houve_troca:
            break

    return copia, comparacoes, trocas


def selection_sort(lista):
    """Selection sort crescente. Devolve (lista_ordenada, comparacoes,
    trocas): conte cada comparacao entre candidatos e as trocas reais
    (nao conte a troca de um valor consigo mesmo)."""
    copia = lista.copy()
    comparacoes = 0
    trocas = 0

    for i in range(len(copia)):
        menor = i

        for j in range(i + 1, len(copia)):
            comparacoes += 1

            if copia[j] < copia[menor]:
                menor = j

        if menor != i:
            copia[i], copia[menor] = copia[menor], copia[i]
            trocas += 1

    return copia, comparacoes, trocas


def insertion_sort(lista):
    """Insira cada proximo valor na posicao certa do trecho ja ordenado.
    Devolve uma copia; nao altera a entrada."""
    copia = lista.copy()

    for i in range(1, len(copia)):
        valor = copia[i]
        j = i - 1

        while j >= 0 and copia[j] > valor:
            copia[j + 1] = copia[j]
            j -= 1

        copia[j + 1] = valor

    return copia


def quicksort(lista):
    """(Desafio) Quicksort recursivo, separando menores, iguais e maiores
    que o pivo. Devolve uma copia."""
    if len(lista) <= 1:
        return lista.copy()

    pivo = lista[len(lista) // 2]

    menores = []
    iguais = []
    maiores = []

    for valor in lista:
        if valor < pivo:
            menores.append(valor)
        elif valor == pivo:
            iguais.append(valor)
        else:
            maiores.append(valor)

    return quicksort(menores) + iguais + quicksort(maiores)


# ---------- Bloco 2: dois indices e janela ----------

def eh_palindromo(texto):
    """True se a sequencia for igual de tras para frente. Maiusculas e
    espacos contam."""
    esquerda = 0
    direita = len(texto) - 1

    while esquerda < direita:
        if texto[esquerda] != texto[direita]:
            return False

        esquerda += 1
        direita -= 1

    return True


def par_que_soma(lista, alvo):
    """Lista JA ORDENADA. Dois indices distintos cuja soma e alvo, ou
    (-1, -1). Use dois indices, sem laco dentro de laco."""
    esquerda = 0
    direita = len(lista) - 1

    while esquerda < direita:
        soma = lista[esquerda] + lista[direita]

        if soma == alvo:
            return esquerda, direita
        elif soma < alvo:
            esquerda += 1
        else:
            direita -= 1

    return -1, -1


def remove_repetidos_ordenada(lista):
    """Lista JA ORDENADA. Copia com uma ocorrencia de cada valor."""
    if len(lista) == 0:
        return []

    resultado = [lista[0]]

    for i in range(1, len(lista)):
        if lista[i] != lista[i - 1]:
            resultado.append(lista[i])

    return resultado


def soma_maxima_janela(lista, k):
    """Maior soma de um trecho consecutivo de tamanho k (1 <= k <= n).
    Atualize a janela sem somar tudo de novo."""
    soma = sum(lista[:k])
    maior = soma

    for i in range(k, len(lista)):
        soma = soma - lista[i - k] + lista[i]

        if soma > maior:
            maior = soma

    return maior


def conta_janelas_acima(lista, k, limite):
    """(Desafio) Quantas janelas consecutivas de tamanho k tem soma
    ESTRITAMENTE maior que limite. Atualize a soma em tempo constante."""
    soma = sum(lista[:k])
    quantidade = 0

    if soma > limite:
        quantidade += 1

    for i in range(k, len(lista)):
        soma = soma - lista[i - k] + lista[i]

        if soma > limite:
            quantidade += 1

    return quantidade


# ---------- Bloco 3: contagem por chave ----------

def conta_frequencias(lista):
    """Dicionario com a frequencia de cada valor."""
    frequencias = {}

    for valor in lista:
        if valor in frequencias:
            frequencias[valor] += 1
        else:
            frequencias[valor] = 1

    return frequencias


def mais_frequente(lista):
    """Valor mais frequente; em empate, o que apareceu primeiro.
    Lista nao vazia."""
    frequencias = conta_frequencias(lista)

    maior = 0
    resultado = None

    for valor in lista:
        if frequencias[valor] > maior:
            maior = frequencias[valor]
            resultado = valor

    return resultado


def primeiro_unico(lista):
    """Primeiro valor que aparece uma unica vez, ou None. Use dicionario."""
    frequencias = conta_frequencias(lista)

    for valor in lista:
        if frequencias[valor] == 1:
            return valor

    return None
