def conta_frequencias(lista):
    frequencias = {}
    for item in lista:
        if item in frequencias:
            frequencias[item] += 1
        else:
            frequencias[item] = 1
    return frequencias


def hash_soma(palavra, tamanho):
    soma = 0
    for letra in palavra:
        soma += ord(letra)  # ord() pega o valor numérico da letra
    return soma % tamanho


def gavetas_com_colisao(palavras, tamanho):
    gavetas = {}
    
    # Distribui as palavras nas gavetas usando a função de hash
    for palavra in palavras:
        indice = hash_soma(palavra, tamanho)
        if indice in gavetas:
            gavetas[indice] += 1
        else:
            gavetas[indice] = 1
            
    # Conta quantas gavetas guardaram mais de uma palavra
    total_colisoes = 0
    for quantidade in gavetas.values():
        if quantidade > 1:
            total_colisoes += 1
            
    return total_colisoes


def mais_frequente(lista):
    if not lista:
        return None
        
    frequencias = conta_frequencias(lista)
    
    campeao = None
    maior_contagem = 0
    
    for item, contagem in frequencias.items():
        if contagem > maior_contagem:
            maior_contagem = contagem
            campeao = item
            
    return campeao