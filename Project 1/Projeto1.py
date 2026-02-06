'''
João Fidalgo
103471
2021/2022
Projeto 1
'''





#1.2.1
def eh_erro(par_letras):
    '''Esta função recebe um par de letras e avalia se as letras são a mesma do alfabeto, mas diferem no seu tamanho,
     ou seja, uma é maiúscula e a outra é minúscula.'''
    if par_letras[0].isupper():
        res = par_letras[0].lower() == par_letras[1] #Se a primeira letra for maíuscula, e a transformarmos em
        # minúscula e esta for igual à seguinte conclui-se que temos um erro do tipo "Xx".
    else:
        res = par_letras[0].upper() == par_letras[1] #Se a primeira letra for minúscula, e a transformarmos em
        # maíuscula e esta for igual à seguinte conclui-se que temos um erro do tipo "xX".
    return res #É o valor lógico das condições anteriores.


def corrigir_palavra(string):
    '''Esta função recebe uma string e avalia os seus carateres constituintes dois a dois, através da função auxiliar
     eh_erro, e remove os pares de letras em que, esta mesma função auxiliar, retornar True. Sempre que for removido um
     par de letras com um erro do tipo "Xx" ou "xX", para qualquer letra do alfabeto, a função recomeça a avaliar os
     pares de carateres consituintes da string avaliada. Quando, numa iteração, a função auxiliar retornar False, para
     todos os pares de letras a variável "reiniciar" muda para False e o ciclo "while" deixa de reiniciar, devolvendo
     assim a string já sem os erros'''
    reiniciar = True
    while reiniciar:
        for i in range(len(string)):#i representa o índice dos carateres da string que vai ser avaliada.
            if i == len(string) - 1:#Caso i seja igual ao último índice da string, o ciclo "while"
                # para, pois já não há pares para avaliar e, como tal não há mais erros a ser removidos.
                reiniciar = False
            elif eh_erro(string[i:i+2]):#Caso i seja diferente do último índice da string e a função
                # eh_erro retornar True para o par de letras de índice "i" e "i+1", representadas pela
                # função built-in de "slicing", este par de letras é removido da string através da função
                # built-in de "replace".
                string = string.replace(string[i:i+2], "")
                break   #Este break serve para reiniciar o loop for, ou seja, após remover algum erro,
                # volta-se a avaliar a string do princípio.
    return string


#1.2.2
def eh_anagrama(palavra, anagrama):
    '''Esta função recebe duas strings, palavra e anagrama, e devolve um valor lógico caso sejam anagramas uma da outra.
     Para tal, a função tem que verificar se o tamanho das duas strings é igual, e se não são exatamente a mesma palavra.
     Depois destas verificações, a função transforma os carateres constituintes dos argumentos dados (palavra, anagrama)
     em letras maíusculas, pois o tamanho das letra não importa para esta verificação de se é anagrama ou não. De
     seguida, irá verificar a quantidade de cada letra em cada string, caso as quantidades sejam iguais, todas as letras
     iguais serão removidas das duas strings, caso não sejam conlui-se logo que, as duas strings, não são anagramas uma
     da outra e a função retorna False. Esta verificação será feita até ambas strings serem vazias, ou a quantidade de
     letras for diferente, como já referido. Caso ambas as, palavra e anagrama, acabem vazias conclui-se que, de facto,
     são anagramas e a função retorna True.'''
    palavra = palavra.upper() #Transformação de todos os carateres do primeiro argumento para maíusculas.
    anagrama = anagrama.upper() #Transformação de todos os carateres do segundo argumento para maíusculas.
    if len(anagrama) != len(palavra) or palavra == anagrama: #Verificação do tamanho das duas strings e se as duas
        # são exatamente iguais.
        return False #Caso alguma das condições anteriores se verifique a função retorna False.
    else:
        while anagrama != "": #Ciclo "while" que apenas termina quando a segunda string for vazia, o que implica a
            # primeira também o ser.
            for letra in anagrama: #Ciclo "for" que serve para avaliar letra a letra da segunda string.
                if palavra.count(letra) == anagrama.count(letra): #Se a quantidade de uma letra na palavra for igual
                    # à quantidade no anagrama, são retiradas todas as letras, iguais à contada, das
                    # duas strings avaliadas.
                    anagrama = anagrama.replace(letra, "")
                    palavra = palavra.replace(letra, "")
                else:
                    return False #Caso a quantidade de alguma letra seja diferente nas duas strings a função retorna
                    # False.
        return True


#1.2.3
def corrigir_doc(doc):
    '''Esta função recebe uma string, doc, e devolve a mesma string mas alterada, sem todos os erros que as funções
     corrigir_palavra e eh_anagrama definem. Para tal, é preciso verificar a validade do argumento, ou seja, se
     corresponde a uma string, se tem mais do que um espaço seguido, e se os carateres consituintes são apenas letras
     e/ou espaços. Depois, caso o argumento seja válido, cria-se uma lista com elementos que correspondem às cadeias de
     carateres separadas por um espaço. Depois aplica-se a função corrigir_palavra para cada elemento da lista. Por fim
     aplica-se a função eh_anagrama cada palavra, caso alguma das seguintes, seja anagrama dessa mesma palavra remove-se
     da lista. Por fim utilizando a função bulit-in "join" transforma-se a lista de volta numa string com os erros já
     retirados'''
    if isinstance(doc, str) and "  " not in doc:#Verificação da validade dos argumento (tipo e espaços seguidos).
        for carater in doc:
            if not carater.isalpha() and carater != " ":#Verificação da validade do argumento (elementos são letras
                # e/ou espaços.
                raise ValueError("corrigir_doc: argumento invalido") #Caso inválido, retorna um erro.
        lista_doc = doc.split() #Transformação em lista.
        for i in range(len(lista_doc)):
            lista_doc[i] = corrigir_palavra(lista_doc[i]) #Aplicação da função corrigir_palavra em todos os elementos
            # da lista, para corrigir erros.
        for palavra in lista_doc:
            for possivel_anagrama in lista_doc:
                if eh_anagrama(palavra, possivel_anagrama): #Aplicação da função eh_anagrama nas palavras constituintes
                    # e nas seguintes possíveis anagramas (possivel_anagrama), da lista e remoção dos anagramas.
                    lista_doc.remove(possivel_anagrama)
        doc_filtrado = " ".join(lista_doc) #Transformção da lista numa string, cada elemento separado por um espaço.
        return doc_filtrado #Devolve o doc já corrigido.
    else:
        raise ValueError("corrigir_doc: argumento invalido")


#2.2.1
def obter_posicao(letra,numero):
    '''Esta função recebe uma letra C,B,E ou D (string de lenght igual a 1) e um número inteiro de 1 a 9, e devolve um
     outro número inteiro de 1 a 9. Em especifico esta função representa os movimentos básicos possíveis de um teclado
     de código de números, ou seja se a letra do argumento for C o valor devolvido será o valor que estará em cima do
     teclado do número dado à função. Para tal se se andar para cima (letra = C) se adiciona 3 ao número dado, se se
     andar para baixo (letra = B) se subtrai 3 ao valor dado, se se andar para a direita (letra = D) se adiciona 1 ao
     valor dado e, se se andar para esquerda (letra = E) do valor dado se subtrai 1. Contudo, se o número dado for
     diferente de 5, dependendo da letra dada, pode não ficar enquadrado nos valores de 1 a 9, logo se o número dado
     pertencer à linha de cima e se a letra dada for C não acontece nada, o mesmo acontece para a linhda de baixo e as
     colunas da esquerda e da direita.'''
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
    '''Esta função recebe instrucoes (cadeia de carateres) C, B, E, ou D e numero, um número de 1 a 9, e devolve um
     número também de 1 a 9. Esta função faz o mesmo que a função anterior (obter_posicao) mas com instrucoes mais
     complexas, com um ou mais passos. Para tal, itera-se a função obter_posicao, como primeiro argumento cada letra das
     instrucoes e como segundo argumento, primeiramente o numero dado pelo utilizador, e para as seguintes iterações o
     numero dado pela função obter_posicao na última iteração realizada pelo ciclo "for". Quando todas as letras tiverem
     sido avaliadas pelo ciclo "for" a função retorna o último numero dado.'''
    for letra in instrucoes:#Avalia cada letra pertencente às instrucoes.
        numero = obter_posicao(letra, numero) #Obtém o valor de obter_posicao da letra que está a passar pelo ciclo
        # "for" e o número da última iteração.
    return numero


#2.2.3
def obter_pin(tuplo):
    '''Esta função recebe um tuplo contendo entre 4 e 10 sequências de movimentos e devolve o tuplo de inteiros que
     contêm o pin codificado de acordo com os movimentos dados. Para o fazer, tem antes de validar o argumento, e para
     isso verifica se o argumento dado é um tuplo, e se o seu tamanho está entre 4 e 10, inclusive. Também precisa de
     verificar se para cada sequência fornecida dentro do tuplo, os seus constituintes são um C, um B, um E, ou um D.
     Após a validação, é apenas necessário realizar a rotina obter_digito para cada elemento do tuplo, tendo em conta
     que sempre que se vai iterar um próximo elemento do tuplo, o segundo argumento da função obter_digito será o
     último digito guardado numa lista inicialmente vazia, que vai adicionando os numeros dados por cada cadeia de
     carateres do tuplo. No final esta lista (pin) será transformada num tuplo de elementos, o numeros dados por cada
     iteração do ciclo for e da função obter_digito.'''
    movimentos = ("C", "B", "E", "D")
    pin = []
    pos = 5 #A posição inicial para qualquer codigo será 5.
    if isinstance(tuplo, tuple) and 4 <= len(tuplo) <= 10: #Validação do argumento dado.
        for seq in tuplo:
            for carater in seq:
                if carater not in movimentos:
                    raise ValueError("obter_pin: argumento invalido") #Caso não seja válido, retorna False.
            if isinstance(seq, str) and len(seq) >= 1: #Validação dos constituintes do argumento dado.
                    numero = obter_digito(seq, pos)
                    pin.append(numero) #Adição do último numero à lista "pin".
                    pos = numero #Último numero dado será a próxima posição inicial do próximo elemento do tuplo.
            else:
                raise ValueError("obter_pin: argumento invalido")
        return tuple(pin) #Devolda o tuplo da lista pin.
    else:
        raise ValueError("obter_pin: argumento invalido")


#3.2.1/4.2.1
def avalia_cifra(cifra):
    '''Esta função recebe um argumento de qualquer tipo e devolve um valor lógico. Caso o argumento seja um string cujos
    elementos são apenas letras minúsculas, que não começa nem/ou não acaba com um hífen "-", nem tem dois ou mais
    hífens seguidos. Para se verificar isso transforma-se a string numa lista em que cada elemento é uma cadeia de um
    ou mais carateres, que estavam antes separados por um hífen na string. Depois verifica-se se as letras são todas
    minúsculas e se o forem, tranforma-se agora a lista numa string sem espaços, que depois se apenas for constituida
    por letras minúsculas retorna True. Se o argumento não corresponder a alguma destas definições a funçãl retorna
    False.'''
    if isinstance(cifra, str):
        lista = cifra.split("-") #Criação de uma lista composta pelos elementos separados por hífens.
        vazio = ""
        if vazio not in lista: #Verificação de hífens seguindos.
            for cadeias in lista:
                if cadeias.islower(): #Verificação do tamanho das letras.
                    elemento = "".join(lista) #Transformação da lista numa string.
                    return elemento.isalpha() #Verificação do tipo dos carateres.
                else:
                    return False
        else:
            return False
    else:
        return False

def avalia_checksum(checksum):
    '''Esta função  recebe um argumento de qualquer tipo (checksum) e devolve um valor lógico. Caso o argumento seja
     string e comece por "[" e acabe em "] e no meio dos parênteses retos for constituido por cinco letras, a função
     retorna True, caso contrário retorna False.'''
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
    '''Esta função  recebe um argumento de qualquer tipo (tuplo) e devolve um valor lógico. Caso o argumento dado seja
    um tuplo, de lenght maior ou igual a 2, e cada elemento do tuplo seja um número inteiro positivo a função retorna
    True, caso contrário retora False. '''
    if isinstance(tuplo, tuple) and len(tuplo) >= 2: #Verificação do tamanho e do tipo do argumento.
        for numero in tuplo:
            if not isinstance(numero,int) or numero < 0: #Verificação se os elementos do tuplo são inteiros positivos.
                return False
        return True
    else:
        return False


def eh_entrada(entrada):
    '''Esta função  recebe um argumento de qualquer tipo (entrada) e devolve um valor lógico. Caso o argumento seja
    um tuplo de lenght igual a 3, se a função avalia_cifra retornar True depois de avaliar o primeiro elemento do tuplo,
     se a função avalia_checksum retornar True depois de avaliar o segundo elemento do tuplo e se a função avalia_tuplo
     retornar True depois de avaliar o terceiro elemento do tuplo, a função eh_entrada retorna True, caso alguma destas
     condições falhe a função retorna False, e o argumento não é entrada.'''
    if isinstance(entrada, tuple) and len(entrada) == 3 and avalia_cifra(entrada[0]) and avalia_checksum(entrada[1])\
            and avalia_tuplo(entrada[2]): #Validação do argumento dado.
        res = True
    else:
        res = False
    return res


#3.2.2
def conta_carateres(cadeia_carateres):
    '''Esta função recebe uma cadeia de caraterese e retorna um dicionário (aparicoes) que contém o número de vezes que
    cada letra aparece na cadeia de carateres. Para tal cria-se uma lista de carateres, constituintes da cadeia de
     carateres dada, ordenada, onde depois é contada e quantidade de cada letra, sendo adicionadas as letras como chaves
      e a quantidade numérica como valores, ao dicionário aparicoes.'''
    aparicoes = {}
    cadeia_carateres = list(cadeia_carateres)
    cadeia_carateres_ordenada = sorted(cadeia_carateres)
    for letra in cadeia_carateres_ordenada:
        if letra in aparicoes:
            aparicoes[letra] += 1  #Caso apareça mais do que uma vez conta-se seguidamente.
        else:
            aparicoes[letra] = 1   #Caso apenas haja uma letra, o valor dessa letra nas aparicoes é 1.
    return aparicoes


def validar_cifra(cifra,checksum):
    '''Esta função recebe duas strings, cifra e checksum, e devolve um valor lógico. Caso as funções avalia_cifra e
    avalia_checksum retornem True depois de avaliarem os argumentos dados, respetivamente. De seguida cria-se uma string
    constituida por cinco letras por ordem da esquerda para a direita das que aparecem mais vezes para as que aparecem,
    menos. Depois compara-se essa string (cinco_letras) com as cinco letras que estão entre os parênteses retos do
    checksum, e caso sejam iguais, a função devolde True, se não retorna False.'''
    if avalia_cifra(cifra) and avalia_checksum(checksum): #Validação dos argumentos em separado.
        cadeia_carateres = cifra.replace("-", "")
        aparicoes = conta_carateres(cadeia_carateres)
        cinco_letras = ""
        lista_repeticoes = list(aparicoes.values())
        lista_letras = list(aparicoes.keys())
        for i in range(len(lista_letras)): #i é o índice dos elementos da lista_letras, e o ciclo "for" vai percorre-los
            #a todos.
            maximo = max(lista_repeticoes) #Máximo da lista de quantidade de vezes que cada letra aparece.
            letra = lista_letras[lista_repeticoes.index(maximo)]
            letra_mais_repetida = letra
            cinco_letras = cinco_letras + letra_mais_repetida  #Adção da letra mias repetida às cinco letras.
            lista_letras.remove(letra_mais_repetida)
            lista_repeticoes.remove(maximo)
            if len(cinco_letras) == 5: #Quando cinco_letras atingir um lenght igual a 5 o ciclo "for termina".
                break
        mais_repetidas = "[" + cinco_letras + "]"
        if mais_repetidas == checksum: #Comparação das cinco_letras com as cinco letras do meio do checksum
            return True
        else:
            return False


#3.2.3
def filtrar_bdb(bdb):
    '''Esta função recebe uma lista (bdb) e devolve uma lista com as entradas incorretas. Também valida o argumento, ou
    seja, se o argumento não for uma lista e/ou, o seu length não for maior ou igual a 1 a funções levante um erro, e/ou
    pelo menos um dos seus elementos constiuintes não for uma entrada, isto é, se a função eh_entrada retornar False,
    depois de avaliar cada entrada da lista. Caso estas condições não se verifiquem sobra apenas verificar se a checksum
    corresponde à cifra, para isso usa-se a função anteriormente deifinida validar_cifra, como argumento o primeiro e
    o segundo elemento de cada elemento da lista.'''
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
    '''Esta função recebe um tuplo de números inteiros positivos e devolve a menor diferença positiva entre
    quaisquer dois elementos do tuplo. Para isso cria-se uma lista onde se vai adicionar as diferenças de entre
    todos os números do tuplo. Depois usa-se a função built-in "min" e obtém-se a menor diferença entra quaisquer
    valores do tuplo, ou seja, o número de segurança'''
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
    '''Esta função recebe uma cadeia de carateres (cifra) e um número inteiro positivo (numero_de_seguranca) e
    devolve uma cadeia de carateres já decifrada. Para decifrar a cifra cria-se uma lista cujos constituintes
    são os elementos da cifra separados por hífens. Como cada letra vai mover-se no alfabeto um número de vezes
    igual ao número_de_seguranca, caso o numero de seguranca seja menor que 26 basta mover-se no alfabeto esse número
    de vezes, caso seja maio faz-se a divisão inteira desse valor por 26, quantidade de letras no alfabet e depois o
    número que der será a quantidade de letras que se vai andar no alfabeto a partir de "a". Todos estes movimenotos
    são intercalados com as condições de se o indice da letra a alterar for par ou ímpar. Se for par adiciona-se 1
    ao movimento que se vai fazer no alfabeto caso seja ímpar subtrai-se 1 ao valor que se vai andar no alfabeto.'''
    alfabeto = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u",
                "v", "w", "x", "y", "z"]
    cadeia_carateres = cifra.replace("-", " ")
    cadeia_carateres = list(cadeia_carateres)
    deslocacao1 = numero_de_seguranca % 26
    i_cadeia_carateres = 0
    while i_cadeia_carateres != len(cadeia_carateres):
        for letra in cadeia_carateres:
            if letra != " ":
                i_alfabeto = alfabeto.index(letra)
                if i_cadeia_carateres % 2 == 0:  #Se o índice da letra for par
                    mudanca = deslocacao1 + i_alfabeto + 1
                else: #Se o índice da letra for ímpar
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
    '''Esta função recebe uma lista contendo um ou mais tuplos (entradas) e devolve uma lista que contém as cifras
    de cada entrada decifradas. Também valida o argumento dado, ou seja verifica se o argumento é uma lista e/ou se
    a função eh_entrada retornar False depois de avaliar os elementos da lista. Caso nenhuma das últimas condições
    se verifique cria-se uma lista (lista_decifrada) onde se vai adicionar apenas os primeiros elementos de cada entrada
    depois de decifradas.'''
    if not isinstance(lista_entradas, list): #Validação do argumento.
        raise ValueError("decifrar_bdb: argumento invalido")
    lista_decifrada = []
    for entrada in lista_entradas: #Validação dos elementos do argumento.
        if not eh_entrada(entrada):
            raise ValueError("decifrar_bdb: argumento invalido")
        else:
            num_de_seguranca = obter_num_seguranca(entrada[2])  #Obter o numero de segurança.
            decifrado = decifrar_texto(entrada[0], num_de_seguranca)    #Obter a cifra decifrada com o numero de
                #seguranca da sua entrada.
            lista_decifrada.append(decifrado)  #Adição de cadcifra decifrada à lista.
    return lista_decifrada


#5.2.1
def eh_utilizador(utilizador):
    '''Esta função recebe um argumento de qualquer tipo (utilizador) e devolve um valor lógico. Para tal tem que
    se verificar várias condições e se todas estiverem corretas a função retorna True, caso contrário retorna False.
    Verifica-se o tipo da argumento e o seu lenght, depois verifica-se se as suas keys, caso seja de facto um
    dicionário, são exatamente "name", "pass" e "rule". Depois verifica também certas condições para cada elemento
    do dicionário tais como o seu tipo e tamanho. Por fim para a chave "rule" caso seja também um dicionário verifica
    se os seus constituintes são extamente "Vals" e "char" e novamente verifica o tipo e tamanho de cada valor
    correspondente a estas chaves. Caso tudo isto se verifique a função retorna True, caso contrário retorna False.'''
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
    '''Esta função recebe uma cadeia de carateres (senha) e devolve um valor lógico. Caso a senha tenha pelo menos um
    par de letras repetidas devolve True, caso contrário devolve False.'''
    conta_pares_de_carates = 0
    for i_senha in range(len(senha) - 1):
        if senha[i_senha] == senha[i_senha + 1]:
            conta_pares_de_carates += 1
    if conta_pares_de_carates == 0:
        return False
    return True

def conta_vogais(senha):
    '''Esta função recebe uma cadeia de carateres (senha) e devolve um valor lógico. Caso a senha contenha pelos menos
    3 vogais a função devolve True, caso contrário, devolve False.'''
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
    '''Esta função recebe uma senha e uma regra e devolve um valor lógico. Caso a letra que aparece nos vals da regra
    apareça um número de vezes que se enquadre naquele intervalo, a função retorna True, caso contrário retorna False.'''
    conta_repeticoes = 0
    if regra["vals"][0] > regra["vals"][1]:
        return False
    for carater in senha:
        if regra["char"] == carater:
            conta_repeticoes += 1
    if regra["vals"][0] <= conta_repeticoes <= regra["vals"][1]:
        return True


def eh_senha_valida(senha, regra):
    '''Esta função recebe uma cadeia de carateres correspondente a uma senha e um dicionário que representa a regra
    individual da criação de uma senha e devolve um valor lógico. Caso todas as regras gerais e individuais se
    verifiquem a função retorna True'''
    if not conta_pares(senha) or not\
            conta_vogais(senha) or not\
            regras_individuais(senha, regra):
        return False
    return True


#5.2.3
def filtrar_senhas(lista_dicionarios):
    '''Esta função recebe uma lista contendo um ou mais dicionários correpondentes às entradas e devolve a lista
    ordenada de utilizadores com senhas erradas. Também valida os argumentos. '''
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
