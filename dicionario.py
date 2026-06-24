# Q01

def contagem_caracteres(texto):
    resultado = {}

    for letra in texto:
        if letra in resultado:
            resultado[letra] = resultado[letra] + 1
        else:
            resultado[letra] = 1

    return resultado

frase = "python programming"
resultado = contagem_caracteres(frase)
print(resultado)


# Q02

arquivo = open("estomago.txt", "r", encoding="utf-8")
texto = arquivo.read().lower()
arquivo.close()

palavras = texto.split()

contagem = {}

for palavra in palavras:
    if palavra in contagem:
        contagem[palavra] = contagem[palavra] + 1
    else:
        contagem[palavra] = 1

lista = list(contagem.items())

for i in range(len(lista)):
    for j in range(i + 1, len(lista)):
        if lista[j][1] > lista[i][1]:
            lista[i], lista[j] = lista[j], lista[i]

print(dict(lista))


# Q03

def mesclar_dicionarios(dic1, dic2):
    resultado = {}

    for chave in dic1:
        resultado[chave] = dic1[chave]

    for chave in dic2:
        if chave in resultado:
            if dic2[chave] > resultado[chave]:
                resultado[chave] = dic2[chave]
        else:
            resultado[chave] = dic2[chave]

    return resultado

dicionario1 = {'a': 1, 'b': 2, 'c': 3}
dicionario2 = {'b': 4, 'd': 5}

resultado = mesclar_dicionarios(dicionario1, dicionario2)
print(resultado)


# Q04

def filtrar_dicionario(dados, chaves):
    resultado = {}

    for chave in chaves:
        if chave in dados:
            resultado[chave] = dados[chave]

    return resultado

dados = {'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5}
chaves_filtradas = ['a', 'c', 'e']

resultado = filtrar_dicionario(dados, chaves_filtradas)
print(resultado)


# Q05

def resultado_votacao(votos):
    totais = {}

    for sessao in votos:
        for candidato in sessao:
            if candidato in totais:
                totais[candidato] = totais[candidato] + sessao[candidato]
            else:
                totais[candidato] = sessao[candidato]

    soma_total = 0

    for candidato in totais:
        soma_total = soma_total + totais[candidato]

    resultado = {}

    for candidato in totais:
        percentual = (totais[candidato] * 100) / soma_total
        resultado[candidato] = (totais[candidato], round(percentual, 2))

    return resultado

votos = [
    {'candidato_A': 120, 'candidato_B': 85, 'candidato_C': 90},
    {'candidato_A': 110, 'candidato_B': 95, 'candidato_C': 80},
    {'candidato_A': 130, 'candidato_B': 78, 'candidato_C': 105}
]

resultado = resultado_votacao(votos)
print(resultado)