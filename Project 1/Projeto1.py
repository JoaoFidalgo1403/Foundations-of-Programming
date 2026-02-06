# Projeto realizado por:
# João Fidalgo | nº103471 | joao.fidalgo.1403@tecnico.ulisboa.pt

#1.2.1
def check_error(par_letras):
    '''Esta função recebe um par de letras e avalia se as letras são a mesma do
    alfabeto, mas diferem no seu tamanho, ou seja, uma é maiúscula e a outra é minúscula.'''
    if par_letras[0].isupper():
        res = par_letras[0].lower() == par_letras[1]
    else:
        res = par_letras[0].upper() == par_letras[1]
    return res


def corrigir_palavra(stringinput):
    reiniciar = True
    while reiniciar:
        upperlimit = len(stringinput) - 1
        for i in range(len(stringinput)):
            if i == upperlimit:
                reiniciar = False
            elif check_error(stringinput[i:i+2]):
                stringinput = stringinput.replace(stringinput[i:i+2], "")
                break
    return stringinput



#1.2.2
def eh_anagrama(palavra, anagrama):
    palavra = palavra.upper()
    anagrama = anagrama.upper()
    if len(anagrama) != len(palavra) or palavra == anagrama:
        return False
    else:
        while anagrama != "":
            for letra in anagrama:
                if palavra.count(letra) == anagrama.count(letra):
                    anagrama = anagrama.replace(letra, "")
                    palavra = palavra.replace(letra, "")
                else:
                    return False
        return True


#1.2.3
def corrigir_doc(doc):
    if isinstance(doc, str) and "  " not in doc:
        for carater in doc:
            if not carater.isalpha() and carater != " ":
                raise ValueError("corrigir_doc: argumento invalido")
        lista_doc = doc.split()
        for i in range(len(lista_doc)):
            lista_doc[i] = corrigir_palavra(lista_doc[i])
        for palavra in lista_doc:
            for possivel_anagrama in lista_doc:
                if eh_anagrama(palavra, possivel_anagrama):
                    lista_doc.remove(possivel_anagrama)
        doc_filtrado = " ".join(lista_doc)
        return doc_filtrado
    else:
        raise ValueError("corrigir_doc: argumento invalido")


#2.2.1
def obter_posicao(letra,numero):
    estrutura = [[1, 2, 3], [7, 8, 9], [1, 4, 7], [3, 6, 9]]
    if letra == "C" and numero not in estrutura[0]:
        numero -= 3
    elif letra == "B" and numero not in estrutura[1]:
        numero += 3
    elif letra == "E" and numero not in estrutura[2]:
        numero -= 1
    elif letra == "D" and numero not in estrutura[3]:
        numero += 1
    return numero


#2.2.2
def obter_digito(instrucoes,numero):
    for letra in instrucoes:
        numero = obter_posicao(letra, numero)
    return numero


#2.2.3
def obter_pin(tuplo):
    movimentos = ("C", "B", "E", "D")
    pin = []
    pos = 5
    if isinstance(tuplo, tuple) and 4 <= len(tuplo) <= 10:
        for seq in tuplo:
            for carater in seq:
                if carater not in movimentos:
                    raise ValueError("obter_pin: argumento invalido")
            if isinstance(seq, str) and len(seq) >= 1:
                    numero = obter_digito(seq, pos)
                    pin.append(numero)
                    pos = numero
            else:
                raise ValueError("obter_pin: argumento invalido")
        return tuple(pin)
    else:
        raise ValueError("obter_pin: argumento invalido")


#3.2.1/4.2.1
def avalia_cifra(cifra):
    if isinstance(cifra, str):
        lista = cifra.split("-")
        vazio = ""
        if vazio not in lista:
            for cadeias in lista:
                if cadeias.islower():
                    elemento = "".join(lista)
                    return elemento.isalpha()
                else:
                    return False
        else:
            return False
    else:
        return False

def avalia_checksum(checksum):
    if isinstance(checksum, str):
        cad_car = checksum.replace("[", "")
        cad_car = cad_car.replace("]", "")
        if checksum[0] == "[" and checksum[-1] == "]" and cad_car.isalpha() and len(cad_car) == 5:
            return True
        else:
            return False
    else:
        return False

def avalia_tuplo(tuplo):
    if isinstance(tuplo, tuple) and len(tuplo) >= 2:
        for numero in tuplo:
            if not isinstance(numero,int) or numero < 0:
                return False
        return True
    else:
        return False


def eh_entrada(entrada):
    if isinstance(entrada, tuple) and len(entrada) == 3 and avalia_cifra(entrada[0]) and avalia_checksum(entrada[1]) and avalia_tuplo(entrada[2]):
        res = True
    else:
        res = False
    return res


#3.2.2
def conta_carateres(cadeia_carateres):
    aparicoes = {}
    cadeia_carateres = list(cadeia_carateres)
    cadeia_carateres_ordenada = sorted(cadeia_carateres)

    for letra in cadeia_carateres_ordenada:
        if letra in aparicoes:
            aparicoes[letra] += 1
        else:
            aparicoes[letra] = 1
    return aparicoes


def validar_cifra(cifra,checksum):
    if avalia_cifra(cifra) and avalia_checksum(checksum):
        cadeia_carateres = cifra.replace("-", "")
        aparicoes = conta_carateres(cadeia_carateres)
        cinco_letras = ""
        lista_repeticoes = list(aparicoes.values())
        lista_letras = list(aparicoes.keys())
        for i in range(len(lista_letras)):
            maximo = max(lista_repeticoes)
            letra = lista_letras[lista_repeticoes.index(maximo)]
            letra_mais_repetida = letra
            cinco_letras = cinco_letras + letra_mais_repetida
            lista_letras.remove(letra_mais_repetida)
            lista_repeticoes.remove(maximo)
            if len(cinco_letras) == 5:
                break
        mais_repetidas = "[" + cinco_letras + "]"
        if mais_repetidas == checksum:
            return True
        else:
            return False


#3.2.3
def filtrar_bdb(bdb):
    lista = []
    if isinstance(bdb, list) and len(bdb) >= 1:
        for entrada in bdb:
            if not eh_entrada(entrada):
                raise ValueError("filtrar_bdb: argumento invalido")
            elif not validar_cifra(entrada[0], entrada[1]):
                lista.append(entrada)
        return lista
    else:
        raise ValueError("filtrar_bdb: argumento invalido")

#4.2.2
def obter_num_seguranca(tuplo):
    lista_diferencas = []
    for i in range(len(tuplo)):
        n = 0
        while n != len(tuplo):
            diferenca = tuplo[i] - tuplo[n]
            n = n + 1
            if diferenca > 0:
                lista_diferencas.append(diferenca)
    return min(lista_diferencas)


#4.2.3
def decifrar_texto(cifra, numero_de_seguranca):
    alfabeto = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
    cadeia_carateres = cifra.replace("-", " ")
    cadeia_carateres = list(cadeia_carateres)
    deslocacao1 = numero_de_seguranca % 26
    i_cadeia_carateres = 0
    while i_cadeia_carateres != len(cadeia_carateres):
        for letra in cadeia_carateres:
            if letra != " ":
                i_alfabeto = alfabeto.index(letra)
                if i_cadeia_carateres % 2 == 0:
                    mudanca = deslocacao1 + i_alfabeto + 1
                else:
                    mudanca = deslocacao1 + i_alfabeto - 1
                if mudanca >= 26:
                    deslocacao2 = mudanca - 26
                    nova_letra = alfabeto[deslocacao2]
                    cadeia_carateres[i_cadeia_carateres] = nova_letra
                else:
                    nova_letra = alfabeto[mudanca]
                    cadeia_carateres[i_cadeia_carateres] = nova_letra
            i_cadeia_carateres += 1
    decifrado = "".join(cadeia_carateres)
    return decifrado

#4.2.4
def  decifrar_bdb(lista_entradas):
    if not isinstance(lista_entradas, list):
        raise ValueError("decifrar_bdb: argumento invalido")
    lista_decifrada = []
    for entrada in lista_entradas:
        if not eh_entrada(entrada):
            raise ValueError("decifrar_bdb: argumento invalido")
        else:
            num_de_seguranca = obter_num_seguranca(entrada[2])
            decifrado = decifrar_texto(entrada[0], num_de_seguranca)
            lista_decifrada.append(decifrado)
    return lista_decifrada


#5.2.1
def eh_utilizador(utilizador):
    if isinstance(utilizador, dict) and len(utilizador) == 3:
        lista_chaves = list(utilizador.keys())
        if (lista_chaves == ["name", "pass", "rule"] and
                isinstance(utilizador["name"], str) and
                len(utilizador["name"]) >= 1 and
                isinstance(utilizador["pass"], str) and
                isinstance(utilizador["rule"], dict) and
                len(utilizador["rule"]) == 2 and
                list(utilizador["rule"].keys()) == ["vals", "char"] and
                isinstance(utilizador["rule"]["vals"], tuple) and
                len(utilizador["rule"]["vals"]) == 2 and
                isinstance(utilizador["rule"]["vals"][0], int) and
                isinstance(utilizador["rule"]["vals"][1], int) and
                utilizador["rule"]["vals"][0] >= 0 and
                utilizador["rule"]["vals"][1] >= 0 and
                utilizador["rule"]["vals"][0] <= utilizador["rule"]["vals"][1] and
                isinstance(utilizador["rule"]["char"], str) and
                len(utilizador["rule"]["char"]) == 1 and
                96 < ord(utilizador["rule"]["char"]) < 123):
            return True
        else:
            return False
    else:
        return False


#5.2.2
def conta_pares(senha):
    conta_pares_de_carates = 0
    for i_senha in range(len(senha) - 1):
        if senha[i_senha] == senha[i_senha + 1]:
            conta_pares_de_carates += 1
    if conta_pares_de_carates == 0:
        return False
    return True

def conta_vogais(senha):
    vogais = ["a", "e", "i", "o", "u"]
    conta_vogais = 0
    for i_senha in range(len(senha)):
        for i_vogais in range(len(vogais)):
            if senha[i_senha] == vogais[i_vogais]:
                conta_vogais += 1
    if conta_vogais < 3:
        return False
    return True

def regras_individuais(senha, regra):
    conta_repeticoes = 0
    if regra["vals"][0] > regra["vals"][1]:
        return False
    for carater in senha:
        if regra["char"] == carater:
            conta_repeticoes += 1
    if regra["vals"][0] <= conta_repeticoes <= regra["vals"][1]:
        return True


def eh_senha_valida(senha, regra):
    if not conta_pares(senha) or not\
            conta_vogais(senha) or not\
            regras_individuais(senha, regra):
        return False
    return True


#5.2.3
def filtrar_senhas(lista_dicionarios):
    i_lista_dic = 0
    if not isinstance(lista_dicionarios, list) or len(lista_dicionarios) < 1:
        raise ValueError("filtrar_senhas: argumento invalido")
    for dicionario in lista_dicionarios:
        if not isinstance(dicionario, dict):
            raise ValueError("filtrar_senhas: argumento invalido")
        if not eh_utilizador(dicionario):
            raise ValueError("filtrar_senhas: argumento invalido")
    while i_lista_dic < len(lista_dicionarios):
        if eh_senha_valida(lista_dicionarios[i_lista_dic]["pass"], lista_dicionarios[i_lista_dic]["rule"]):
            lista_dicionarios.remove(lista_dicionarios[i_lista_dic])
            i_lista_dic = 0
        else:
            lista_dicionarios[i_lista_dic] = lista_dicionarios[i_lista_dic]["name"]
            i_lista_dic += 1
    return sorted(lista_dicionarios)