'''
João Fidalgo
103471
2021/2022
Projeto 2
'''


# 2.1.1
# Construtor

def cria_posicao(x, y):
    """Esta função recebe dois número inteiros positivos e devolve um tuplo constituido pelos mesmos números, formando
    uma posição de coordenadas x e y. Caso, pelo menos, um dos argumentos dados não seja um inteiro maior que
    0 a função retorna um erro."""
    if isinstance(x, int) and isinstance(y, int) and x >= 0 and y >= 0:  # Validação dos argumentos dados.
        return (x, y)
    else:
        raise ValueError("cria_posicao: argumentos invalidos")  # Levanta um erro, caso pelo menos um dos argumentos
                                                                # seja inválido.


def cria_copia_posicao(p):
    """Esta função recebe uma posição p e devolve uma cópia da mesma, ou seja um tuplo constituido pelas mesmas
    coordendas x e y que p."""
    copia = p
    return copia


# Seletores

def obter_pos_x(p):
    """Esta função recebe uma posição p e devolve a coordenada x da mesma posição. A coordenada x corresponde ao
    primeiro elemnto do tuplo posição, logo o elemento de índice 0 dará a coordenada x."""
    return p[0]


def obter_pos_y(p):
    """Esta função recebe uma posição p e devolve a coordenada y da mesma posição. A coordenada y corresponde ao
    segundo elemnto do tuplo posição, logo o elemento de índice 1 dará a coordenada y."""
    return p[1]


# Reconhecedor

def eh_posicao(arg):
    """Esta função recebe qualquer tipo de argumento e devolve um valor booleano. Caso o argumento dado
    à função seja um tuplo, consituido por dois elementos apenas, e por sua vez, esse dois elementos são
    inteiros positivos, a função retornará True, caso alguma das condições falhe, ou seja, seja falsa, a
    função retornará False."""
    if isinstance(arg, tuple) and len(arg) == 2\
       and isinstance(arg[0], int)\
       and isinstance(arg[1], int)\
       and arg[0] >= 0 and arg[1] >= 0:  # Validação do argumento.
        return True
    else:
        return False


# Teste

def posicoes_iguais(p1, p2):
    """Esta função recebe duas posições p1 e p2, e devolve um valor lógico. Caso p1 e p2 sejam iguais, ou seja,
    sejam tuplos com as mesmas coordenadas a função retorna True. Caso contrário retorna False."""
    if p1 == p2:
        return True
    else:
        return False


# Transformadores

def posicao_para_str(p):
    """Esta função recebe uma posição p como argumento e devolve a mesma posição em string."""
    return str(p)


# Funções de alto nível

def obter_posicoes_adjacentes(p):
    """Esta função recebe uma posição p e devolve um tuplo cujos elementos são as posições adjacentes a p. Para isso
    vai-se tentar criar 4 posições adjacentes, em que a diferença destas para a posição p, é a adição ou subtração de
    1 a um das coordenadas, isto é, se se adicionar 1 ao x de p, iremos obter a posição da direita, se se subtrair 1
    ao x de p iremos obter a posição da esquerda. O mesmo acontece com o y, daí as 4 possíveis posições adjacentes,
    mudando apenas o facto de ser a posição de baixo caso se adicione e a de cima caso se subtraía. Como as coordenadas
    são inteiros positivos, caso numa subtração, uma das coordenadas fique negativa, essa posição não é adicionada à
    lista que no final conterá todas as posições adjacentes, ou seja, é a criação dessa possível posição é ignorada
    pela função built-in "try". A ordem dos "try's" interessa pois as posições adjacente no final têm de estar ordenadas
    pelo sentido do relógio a contar de cima."""
    lista_pos_adj = []
    try:
        lista_pos_adj.append(cria_posicao(obter_pos_x(p), obter_pos_y(p) - 1))  # Tentativa de se criar a posição de
    except:                                                                     # cima.
        pass
    try:
        lista_pos_adj.append(cria_posicao(obter_pos_x(p) + 1, obter_pos_y(p)))  # Tentativa de se criar a posição da
    except:                                                                     # direita
        pass
    try:
        lista_pos_adj.append(cria_posicao(obter_pos_x(p), obter_pos_y(p) + 1))  # Tentativa de se criar a posição de
    except:                                                                     # baixo
        pass
    try:
        lista_pos_adj.append(cria_posicao(obter_pos_x(p) - 1, obter_pos_y(p)))  # Tentativa de se criar a posição da
    except:                                                                     # esquerda
        pass
    return tuple(lista_pos_adj)  #Conversão da lista para um tuplo, imutável.


def ordenar_posicoes(t):
    """Esta função recebe um tuplo t, constituido por posições e devolve um tuplo com as mesmas posições, mas
    ordenadas pela ordem de leitura do prado, ou seja, o valor de y tem maior peso que o valor x. Com isto, usa-se
    a função built-in "sort" que vai ordenar uma lista, igual ao tuplo t dado, por ordem crescente numérica, começando
    por ordenar os y's das posições constituintes, e depois fará o mesmo com os x's das mesmas posições, já ordenadas
    pelos y's. p[1] representa o y e p[0] representa o x de cada posição."""
    lista_t = list(t)
    lista_t.sort(key=lambda p: (p[1], p[0]))

    return tuple(lista_t)


# 2.1.2
# Construtor

def cria_animal(s, r, a):
    """Esta função recebe três argumentos, s, uma string que representa a espécia do animal; r, um inteiro maior
    ou igual que 0 representante da frequência de reprodução; a, também um inteiro, mas apenas maior que zero
    representante da frequência de alimentação. Devolve um dicionário cujos constituintes são as informações
    necessárias para definir um animal do prado. Caso algum dos argumentos não corresponda ao seu devido tipo e
    especificas condições a função retorna um erro. Para além da informação dada para se criar o dicionário, também
    se adiciona outras duas informações, a idade e a fome, que à partida, sempre que se cria um animal são 0."""
    if type(s) != str or len(s) < 1 or type(r) != int or type(a) != int or r <= 0 or a < 0:  # Validação dos argumentos.
        raise ValueError("cria_animal: argumentos invalidos")   # Levanta-se um erro caso alguma das condições se
                                                                # verifique.
    return {"especie": s, "reproducao": r, "alimentacao": a, "idade": 0, "fome": 0}


def cria_copia_animal(a):
    """Esta função recebe um animal a, e devolve uma cópia do mesmo. Para isso usa-se a função definida anteriormente
    cujos argumentos serão os mesmo que os de a. Como a função cria_animal devolve a fome e idade do animal como sendo
    0, terá que se atualizar depois os valores destas chaves no dicionário da copia, igualando os valores de a com os
    da copia."""
    copia = cria_animal(a["especie"], a["reproducao"], a["alimentacao"])
    copia["idade"] = a["idade"]
    copia["fome"] = a["fome"]
    return copia


# Seletores

def obter_especie(a):
    """Esta função recebe um animal a, e devolve a espécie do mesmo."""
    return a["especie"]


def obter_freq_reproducao(a):
    """Esta função recebe um animal a, e devolve a frequência de reprodução do mesmo."""
    return a["reproducao"]


def obter_freq_alimentacao(a):
    """Esta função recebe um animal a, e devolve a frequência de alimentação do mesmo."""
    return a["alimentacao"]


def obter_idade(a):
    """Esta função recebe um animal a, e devolve a idade do mesmo."""
    return a["idade"]


def obter_fome(a):
    """Esta função recebe um animal a, e devolve a fome do mesmo."""
    return a["fome"]


# Modificadores

def aumenta_idade(a):
    """Esta função recebe um animal a, e devolve o mesmo animal a, cuja a idade foi aumentada por 1, destrutivamente."""
    a["idade"] += 1
    return a


def reset_idade(a):
    """Esta função recebe um animal a, e devolve o mesmo animal, cuja idade foi reposta a 0, destrutivamente."""
    a["idade"] = 0
    return a


def aumenta_fome(a):
    """Esta função recebe um animal a, e devolve o mesmo animal a, cuja a fome foi aumentada por 1, destrutivamente.
    Este aumento apenas acontece se a frequência de alimentação for maior que 0, ou seja se o animal dado à função for
     um predador."""
    if obter_freq_alimentacao(a) > 0:   # Verificação do tipo de animal, neste caso, se é predador.
        a["fome"] += 1
    return a


def reset_fome(a):
    """Esta função recebe um animal a, e devolve o mesmo animal, cuja fome foi reposta a 0, destrutivamente."""
    if obter_freq_alimentacao(a) != 0:
        a["fome"] = 0
    return a


# Reconhecedores

def eh_animal(arg):
    """Esta função recebe um argumento de qualquer tipo e devolve um valor lógico. A função retorna True caso se
    trate de um animal, ou seja, se o lenght do dicionário for igual a 5; a espécie seja uma string; a idade, a fome,
     a frequência de reprodução e a frequência de alimentação forem inteiros positivos. Caso algume destas condições
      seja falsa a função retorna False."""
    if len(arg) != 5 or type(obter_especie(arg)) != str or type(obter_fome(arg)) != int \
            or type(obter_idade(arg)) != int or type(obter_freq_reproducao(arg)) != int \
            or type(obter_freq_alimentacao(arg)) != int or obter_fome(arg) < 0 \
            or obter_idade(arg) < 0 or obter_freq_reproducao(arg) < 0 or obter_freq_alimentacao(arg) < 0:
        return False
    return True


def eh_predador(arg):
    """Esta função recebe um argumento e devolve um valor lógico. Caso o argumento se trate de um predador a função
    retorna True, caso contrário retorna False. Para se fazer tal verificação, primeiro é necessário verificar se o
    argumento dado é um animal, através da função já definida, eh_animal, e depois verificar se a frequência de
    alimentação é superior a 0."""
    if eh_animal(arg) and obter_freq_alimentacao(arg) > 0:  # Verificação se o argumento dado é um animal e por sua vez
        return True                                         # um predador.
    return False


def eh_presa(arg):
    """Esta função recebe um argumento e devolve um valor lógico. Caso o argumento se trate de uma presa a função
    retorna True, caso contrário retorna False. Para se fazer tal verificação, primeiro é necessário verificar se o
    argumento dado é um animal, através da função já definida, eh_animal, e depois verificar se a frequência de
    alimentação é igual a 0."""
    if eh_animal(arg) and obter_freq_alimentacao(arg) == 0:
        return True
    return False


# Teste

def animais_iguais(a1, a2):
    """Esta função recebe dois animais a1 e a2, e devolve um valor lógico. Caso os dois argumentos sejam iguais a
    função retorna True, caso contrário retorna False."""
    return a1 == a2     # Valor lógico da condição a1 igual a2


# Transformadores

def animal_para_char(a):
    """Esta função recebe um animal a, e devolve uma string de um caracter correspondente à primeira letra da espécie
    animal dado à função. Caso o animal seja uma presa a letra recebida será minúscula, caso seja um predador será
    maiúscula. """
    if eh_presa(a):     # Verificação do tipo do animal, se é presa.
        return a["especie"][0].lower()  # Obtenção da primeira letra da espécie do animal (minúscula) PRESA
    return a["especie"][0].upper()      # Obtenção da primeira letra da espécie do animal (maiúscula) PREDADOR


def animal_para_str(a):
    """Esta função recebe um animal a, e devolve uma string com os dados relevantes, dependendo do seu tipo de animal
    (se é presa ou predador). No caso dos predadores os dados relevantes são todos os pertencentes ao dicionário que
    os definem, nas presas apenas a espécie, a idade e a frequência aparecerão na string dada pela função. """
    if eh_predador(a):      # Verificação do tipo de animal, se é predador.
        return obter_especie(a) + " [" + str(obter_idade(a)) + "/" + str(obter_freq_reproducao(a)) + ";" \
               + str(obter_fome(a)) + "/" + str(obter_freq_alimentacao(a)) + "]"
        # Obtém-se uma string do tipo "espécie [idade/freq.reprodução;fome/freq.alimentação]"
    return obter_especie(a) + " [" + str(obter_idade(a)) + "/" + str(obter_freq_reproducao(a)) + "]"
    # Obtém-se uma string do tipo "espécie [idade/freq]"

# Funções de alto nível

def eh_animal_fertil(a):
    """Esta função recebe um animal a, e devolve um valor lógico. Caso a idade do animal dado seja superior ou igual à
    sua frequência de reprodução a função retorna True. Caso contrário retorna False."""
    return obter_idade(a) >= obter_freq_reproducao(a)   # Valor lógico da condição.


def eh_animal_faminto(a):
    """Esta função recebe um animal a, e devolve uma valor lógico. Como apenas os predadores podem ter a fome superior
    a 0, esta função apenas poderá retornar True caso o animal a for um predador. PAra além desta condição a fome do
    animal dado também tem de ser superior ou igual à sua frequência de alimentação."""
    if eh_presa(a):     # Verificação dp tipo de animal, se é presa, caso seja, a função retorna False, pois presas não
        return False    # têm fome.
    return obter_fome(a) >= obter_freq_alimentacao(a)   # Se não for uma presa, é um predador, basta apenas obter o
                                                        # valor lógico da condição fome >= frq.alimentação.



def reproduz_animal(a):
    """Esta função recebe um animal a, e devolve um animal igual ao dado à função, diferindo apenas, possivelmente,
    na fome (filhote). A idade do animal a, tem que ser reposta, logo a primeira coisa a fazer é dar reset à idade
    de a, através da função já definida reset_idade. De seguida, cria-se a constante filhote que será igual ao animal
     a, em todos os aspetos. Como a fome do filhote tem de ser 0, através da função reset_fome, alteramos a fome do
     filhote para 0, independentemente se já era 0 ou não"""
    reset_idade(a)                      # Reposição da idade do "progenitor", animal dado à função.
    filhote = cria_copia_animal(a)      # Criação do filhote, cópia de a.
    reset_fome(filhote)                 # Reposição da fome do filhote, animal cópia de a.
    return filhote


# 2.1.3
# Construtor

def cria_prado(d, r, a, p):
    """Esta função recebe um d, dimensão (posição correspondente ao canto inferior direito do prado; r, tuplo de
    posições dos rochedos do prado; a, tuplo constituido por animais (dicionários) que pertencem ao prado; p, tuplo
    de posições que corresponde às posições ocupadas pelos animais. Caso o dicionário "prado" criado e os seus valores
    respeitem as condições dadas pela função eh_prado, a função retorna o próprio dicionário criado. Caso alguma das
    condições falhe, a função levanta um erro."""
    prado = {"limite": d, "rochedos": r, "animais": a, "posicoes animais": p}
    if eh_prado(prado):     # Validação dos argumentos
        return prado
    raise ValueError("cria_prado: argumentos invalidos")        #Lecantamento de um erro caso alguma das condições não
                                                                # se verifique.


def cria_copia_prado(m):
    """Esta função recebe um prado m, e devolve um outro prado copia, cópia do prado dado à função."""
    copia = m
    return copia


# Seletores
def obter_tamanho_x(m):
    """Esta função recebe um prado m, e devolve o tamanho horizontal do prado. Esse valor é dado pela a adição de 1 ao
    x da dimensão d, do prado, pois os valores das coordenadas começam a contar do 0."""
    return obter_pos_x(m["limite"]) + 1


def obter_tamanho_y(m):
    """Esta função recebe um prado m, e devolve o tamanho vertical do prado. Esse valor é dado pela a adição de 1 ao
    y da dimensão d, do prado, pois os valores das coordenadas começam a contar do 0."""
    return obter_pos_y(m["limite"]) + 1


def obter_numero_predadores(m):
    """Esta função recebe um prado m, e devolve um inteiro superior ou igual a 0. Esta função dá a quantidade de
     predadores no prado, par tal, cria-se uma constante 'count' que aumenta cada vez que se encontra um predador
     no tuplo correspondente ao valor da chave "animais" no dicionário m (prado) atravésmde um ciclo for e a condição
     dada pela função eh_predador."""
    count = 0       # Constante que contém a quantidade de predadores.
    for animal in m["animais"]:     # Percorrer todos os animais, do tuplo de animais do prado.
        if eh_predador(animal):
            count += 1      # Aumento da contagem do count.
    return count


def obter_numero_presas(m):
    """Esta função recebe um prado m, e devolve um inteiro superior ou igual a 0. Esta função dá a quantidade de
     presas no prado, para tal, é preciso apenas saber a quantidade de predadores no prado e subtrair-la à quantidade
     de animais geral no prado (lenght do tuplo de animais do prado). Isto só é possível, porque existem apenas
     existem dois tipos de animais (presas ou predadores).  """
    return len(m["animais"]) - obter_numero_predadores(m)


def obter_posicao_animais(m):
    """Esta função recebe um prado m, e devolve um tuplo das posições dos animais do prado m, ordenadas pela ordem de
    leitura. Para tal, é apenas necessário chamar a função ja definida, ordenar_posicoes, que ordena as posicoes de um
    tuplo de acordo com a ordem de leitura."""
    return ordenar_posicoes(m["posicoes animais"])


def obter_animal(m, p):
    """Esta função recebe dois argumentos, um prado m, e uma posição p, e devolve um animal correspondente à posição
    p. Como o índice de uma posição no tuplo das posições dos animais do prado, correponde ao índice de um animal no
    tuplo dos animais do prado, ao percorrer os indices todos do tuplo das posições dos animais do prado, caso
    a posição p seja igual à posição de índice que está a ser iterado no momento, pode-se extrair o animal
    correspondente, do tuplo dos animais, através do mesmo indice."""
    for indice in range(len(m['posicoes animais'])):        # Loop "for" para se iterar sobre todos os índices das
                                                            # posições dos animais, até que o indice seja o índice
        if m['posicoes animais'][indice] == p:              # da posição dada como segundo argumento.
            return m['animais'][indice]


# Modificadores
def eliminar_animal(m, p):
    """Esta função recebe um prado m, e uma posição p, e devolve o mesmo prado m, mas alterado. A alteração que ocorre,
    tal como o nome da função sugere, é a eliminação de um animal e a sua respetiva posição. Para tal, é necessário
    obter u índice da posição p, para se remover tanto o animal como a posição, pois ambos têm o mesmo índice nos
    seus respetivos tuplos. Atrvés do método de "slicing" remove-se o animal e a sua posição dos tuplos m["animais"]
    e m["posicoes animais"] respetivamente."""
    indice = m["posicoes animais"].index(p)
    m["posicoes animais"] = m["posicoes animais"][:indice] + m["posicoes animais"][indice + 1:]
    m["animais"] = m["animais"][:indice] + m["animais"][indice + 1:]
    return m


def mover_animal(m, p1, p2):
    """Esta função recebe  três argumentos, um prado m, e duas posições p1 e p2. O objetivo da função é mover um animal
    ou seja trocar a posição que corresponde a um certo animal (p1) por um nova posição que irá ocupar (p2). Para o
    fazer é necessário primeiro transformar o iterável que contém as posições dos animais numa lista para se poder
    realizar alterações no mesmo. Depois através de um função lambda altera-se o valor p1 para p2, caso a pos seja
    igual a p1, caso não o seja mantém-se o valor de pos. Na mesma linha de código em que se faz esta alteração da
    posição também se altera o a chave que contém os valores das posições dos animais de volta para um tuplo já com
    a posição p1 trocada por p2."""
    m["posicoes animais"] = list(m["posicoes animais"])
    m["posicoes animais"] = tuple(map(lambda pos: p2 if pos == p1 else pos, m["posicoes animais"]))
    return m


def inserir_animal(m, a, p):
    """Esta função recebe três argumentos, um prado m, um animal a, e uma posição p e devolve o mesmo prado, mas
    alterado. A alteração passa pelo adição do animal a, e da posição p, aos tuplos que contêm os animais e as posições
    dos animais respetivamente. Com isto estamos a colocar um animal, novo, numa certa posição do prado, e para o fazer
     basta adicionar um tuplo com o animal que se quer adicionar e um tuplo com a posição que se quer adicionar aos
     tuplos correspondentes às chaves "animais" e "posicoes animais", respetivamente."""
    m["animais"] += (a,)
    m["posicoes animais"] += (p,)
    return m


# Reconhecedores

def eh_prado(arg):
    """Esta função recebe um argumento de qualquer tipo, e devolve um valor lógico. Caso o argumento dado à função
    seja um prado, ou seja, respeite a definição de prado, que é a o valor correspondenete à primeira chave (limite)
    do dicionário prado, ser a posição que ocupa a montanha do canto inferior direito do prado (posição limitante); 
    o valor correspondente à segunda chave (rochedos), ser um tuplo, de lenght superior ou igual a 1, cujos elementos
    são posições; o valor correspondente à terceira chave (animais) ser um tuplo cujos elementos são animais e
    respeitam a definição de animal já referida na função eh_animal; o valor da quarta chave (posições dos animais)
    ser também um tuplo, de lenght igual ao lenght do tuplo da chave anterior, cujos elementos são posições. Para
    validar cada elemento de cada tuplo referido, recorre-se às funções, eh_posicao para o limite, rochedos e para as
    posições animais, e eh_animal para os animais. Para se verificar, se necessário, se os valores das chaves são
    tuplos, recorre-se a uma função interna nao_tuplo."""
    def nao_tuplo(elemento):
        """Função que recebe um argumento de qualaquer tipo e devolve um valor lógico. Caso não seja um tuplo devolve
        True, caso contrário devolve False. Serve para reduzir a dimensão da condição seguinte."""
        if type(elemento) != tuple:
            return True
        return False

    if not isinstance(arg, dict) or not eh_posicao(arg["limite"]) or nao_tuplo(arg["rochedos"]) or \
       nao_tuplo(arg["animais"]) or nao_tuplo(arg["posicoes animais"]) or \
       len(arg["animais"]) != len(arg["posicoes animais"]) or len(arg["animais"]) < 1:
        return False
    for rochedo in arg["rochedos"]:     # Verificação se cada elemento é uma posição, caso não seja, não é um prado
        if not eh_posicao(rochedo):     # e a função retorna False.
            return False
    for animal in arg["animais"]:       # Verificação se cada elemento é um animal, caso não seja, não é um prado
        if not eh_animal(animal):       # e a função retorna False.
            return False
    for posicao in arg["posicoes animais"]:     # Verificação se cada elemento é uma posição, caso não seja, não é
        if not eh_posicao(posicao):             # é um prado, e a função retorna False.
            return False
    return True         # Caso nenhuma das condições anteriores se verifique, conlui-se que o argumento é um prado,
                        # e a função retorna True.


def eh_posicao_animal(m, p):
    """Esta função recebe um prado m, e uma posição p, e devolve um valor lógico. Caso a posição p esteja no tuplo
    do prado que contém as posições dos animais a função retorna True, caso contrário retorna False."""
    return p in m["posicoes animais"]


def eh_posicao_obstaculo(m, p):
    """Esta função recebe um prado m, e uma posição p, e devolve um valor lógico. Caso a posição p seja um obstáculo,
    ou seja, um rochedo ou posições montanha a função retorna True. Para tal, é necessária a verificação das coordenadas de p, ou seja
     se o x ou o y, coordenadas gerais de p, são iguais a 0 ou iguais a uma das coordenadas do limite do prado. Para
     além disso é necessário verificar se a posição p, se encontra no tuplo das posições dos rochedos. Caso nenhuma
     das condições se verifique a função retorna False, pois a posição p não se trata de um obstáculo."""
    if obter_pos_x(p) == 0 or obter_pos_x(p) == obter_pos_x(m["limite"]) or \
            obter_pos_y(p) == 0 or obter_pos_y(p) == obter_pos_y(m["limite"]):
        return True
    return p in m["rochedos"]


def eh_posicao_livre(m, p):
    """Esta função recebe um prado m, e uma posição p, e devolve um valor lógico. Caso a posição não esteja ocupada
    por um animal ou por um obstáculo, é então uma posição livre, passível de ser ocupada, e a função retorna True.
    Caso contrário a função retorna False. Para que a função realize esta avaliação, é necessário percorrer os mesmos
    argumentos fornecidos à função nas funções eh_animal e eh_obstaculo, sendo que, se alguma destas retonar True, a
    função eh_posição_livre retorna False."""
    if eh_posicao_animal(m, p):     # Verificação da posição estar ocupada por um animal.
        return False
    if eh_posicao_obstaculo(m, p):  # Verificação da posição estar ocupada por um obstáculo.
        return False
    return True


# Teste

def prados_iguais(p1, p2):
    """Esta função recebe dois prados p1 e p2, e devolve um valor lógico. Caso p1 seja igual a p2, em todos os aspetos
    a função retorna True, caso contrário retorna False. """
    return p1 == p2


# Transformadores

# Auxiliar ---------------------------------------------------------------------------------------------------------- #
def todas_posicoes(m):
    """Esta função recebe um prado m, e devolve um tuplo com todas as posições correspondentes ao prado. Serve como
    função auxiliar para facilitar a escrita do prado para string."""
    todas_pos = []
    for y in range(obter_tamanho_y(m)):
        for x in range(obter_tamanho_x(m)):
            pos = cria_posicao(x, y)
            todas_pos.append(pos)
    return tuple(todas_pos)
# ------------------------------------------------------------------------------------------------------------------- #


def prado_para_str(m):
    """Esta função recebe um prado m, e devolve a representação em string desse prado conforme as regras de
    representação de cada elemento do tuplo. Cria-se então, um constante chamada lista_pos que contém todas as
    posições do prado, e depois vai se iterar sobre cada posição dessa lista. Caso a posição seja um rochedo,
    ou seja, esteja no tuplo que contém as posições do rochedo, adiciona-se ao prado_str, o carater representante
    dos rochedos. Caso a posição seja uma posição ocupada por um animal, ou seja, esteja no tuplo que contém
    as posições ocupadas por animais, adiciona-se ao prado_str o resultado da função animal_para_char, que dará
    a primeira letra da espécie do animal que é, por sua vez, dado pela função obter_animal. Caso a posição se
    encontre nos extremos do prado, ou seja, nas montanhas, pode-se adicionar um dos três carateres possíveis,
    isto é, se for um canto do prado, em que as coordenadas são 0 e/ou o x e y máximos, adiciona-se um "+"; se
    for uma posição lateral, ou seja, em que apenas o x é mínimo ou máximo, adiciona-se "|"; se for uma posição
    vertical, ou seja, em que apenas o y é mínimo ou máximo, adiciona-se "-". No fim para ficar com uma estrtura
    geométrica desejada, é necessário acrescentar mudanças de linha, sempre que se atinge o comprimento máximo
    de x. Para isso utliza-se um ciclo while continua a adicionar mudanças de linha até que o indice seja
    maior ou igual ao y máximo, exclusive. Para determinar onde acrescentar a mudança de linha é necessário
    fazer-se um cálculo 'indice * comp_linha + indice', sendo que o indice que multiplica pelo comp. da linha
    representa a linha em que nos encontramos, e o acrescimo é o que se tem de adicionar sempre para manter
    a estrutura uniforme."""
    lista_pos = ordenar_posicoes(todas_posicoes(m))
    prado_str = ""
    indice = 0
    acrescimo = 0
    comp_linha = obter_tamanho_x(m)

    for posicao in lista_pos:

        if posicao in m["rochedos"]:
            prado_str += "@"

        elif eh_posicao_animal(m, posicao):
            prado_str += animal_para_char(obter_animal(m, posicao))

        elif obter_pos_x(posicao) == 0 or obter_pos_x(posicao) == obter_pos_x(m["limite"]):
            if 0 < obter_pos_y(posicao) < obter_pos_y(m["limite"]):
                prado_str += "|"
            else:
                prado_str += "+"

        elif obter_pos_y(posicao) == 0 or obter_pos_y(posicao) == obter_pos_y(m["limite"]):
            if 0 < obter_pos_x(posicao) < obter_pos_x(m["limite"]):
                prado_str += "-"

        elif eh_posicao_livre(m, posicao):
            prado_str += "."

    while indice < obter_tamanho_y(m):
        muda_linha = indice * comp_linha + acrescimo
        prado_str = prado_str[:muda_linha] + "\n" + prado_str[muda_linha:]
        indice += 1
        acrescimo += 1

    return prado_str[1:]


# Funções de alto nível

def obter_valor_numerico(m, p):
    """Esta função recebe um prado m, e uma posição p, e devolve um inteiro maior ou igual a 0, que representa
    o valor numérico da posição pela ordem de leitura do prado. Para tal é apenas necessário efetuar um cálculo,
    em que se multiplica o x máximo, pelo y da posição p, (valor que representa a linha em que estamos, terá sempre
    unidades iguais a 0), e se adiciona a este último valor o x da posição p (valor das unidades do valor númerico)."""
    return obter_pos_x(p) + obter_pos_y(p) * obter_tamanho_x(m)


def obter_movimento(m, p):
    """Esta função recebe um prado m, e uma posição p (posição de um animal), e devolve a nova posição que o animal
     correspondente a p, irá ocupar. Para tal, é necessário saber se o animal correspondente à posição p, é presa
     ou pradador, pois se for presa vai apenas para a posição adjacente livre, de indice N (mod adj), em que N é o
      valor numérico de p, e adj é a quantidade de posições adjacentes possíveis. No caso das presas, como já referido
      basta apenas, obter as posições adjacentes e através da função built-in filter, retirar as posições que estão
      ocupadas, por animais ou obstáculos, e retornar a posição de índice N(mod adj) dessa lista de posições.
      No caso dos predadores, estes podem ocupar posições com presas, e dão prioridade a estas. Logo, primeiro
      tenta-se filtrar das posiçções adjacentes, aquelas que têm animais, recorrendo à função built-in filter,
      e de seguida retornar a posição de indice N(mod adj). Caso não haja presas nas posições adjacentes, os
      predadores comportam-se da mesma maneira que as presas (descrito anteriormente). Caso depois de todas
      as filtragens, quer para as presas, quer para os predadores, se não houver posições na lista que contém
      as posições adjacentes favoráveis, o animal mantém-se no mesmo sítio ea função retorna o segundo
      argumentno´, a posição p."""
    adj = obter_posicoes_adjacentes(p)
    animal = obter_animal(m, p)
    if eh_presa(animal):                                                    # Se for presa apenas é necessário filtrar
        adj = tuple(filter(lambda x: eh_posicao_livre(m, x), adj))          # as posições livres, e retornar a posição
        if len(adj) == 0:                                                   # livre de indice N(mod adj)
            return p                                                        # Se adj for vazio, retorn-se a mesma pos.
        return adj[obter_valor_numerico(m, p) % len(adj)]

    if eh_predador(animal):
        adj_presas = tuple(filter(lambda x: eh_presa(obter_animal(m, x)), filter(lambda x: eh_posicao_animal(m, x), adj)))
        # Se for predador primeiro filtra-se as posições com presas e tenta-se obter a que tiver indice N(mod adj).

        if len(adj_presas) == 0:                                                # Caso não haja presas, o predador
            adj = tuple(filter(lambda x: eh_posicao_livre(m, x), adj))          # move-se da mesma forma que uma
            if len(adj) == 0:                                                   # presa.
                return p
            return adj[obter_valor_numerico(m, p) % len(adj)]
        return adj_presas[obter_valor_numerico(m, p) % len(adj_presas)]


# 2.2
# 2.2.1
def geracao(m):
    """Esta função recebe um prado m, e devolve o mesmo prado m, alterado. As alterações feitas no prado, passam por
    todas as interações feitas pelos animais do prado, ou seja, reproduções, alimentação, e mortes. Para tal, primeiro
    cria-se uma lista que contém as posições que os animais do prado m ocupam inicialmente. Depois, através de um ciclo
    for percorre-se toda as posições dessas lista, determinando sempre o animal a que esta mesma posição corresponde,
    a nova posição que o mesmo irá ocupar, através da função obter_movimento, podendo ser a mesma, e aumentando a
    idade e fome(apenas para os predadores, definição na função aumenta_fome) do animal. Tendo em conta que as
    interações são diferentes dependendo do tipo de animal, verifica-se então, se o animal é predador, e se o for,
    caso a sua nova posição seja uma posição ocupada por uma presa (função eh_posição_animal e função eh_presa), quer
    dizer que o predador se alimentou e então é necessário repôr a sua fome (função reset_fome), e eliminar a presa
    comida (função eliminar_animal), por fim move-se o animal para a nova posição.. Caso o animal seja uma presa, este
    não come nem tem variações na fome, logo basta apenas movê-lo para a nova posição.
    Para além dos movimentos e da alimentação também existe a reprodução, consiste em o animal quando, e apenas se,
    mover, deixar na sua posição anterior um filhote (cópia de si mesmo, pode diferir na fome). Para haver reprodução
    é preciso primeiro verificar se o animal é fértil, e se o for haverá A inserção do filhote (função inserir_animal).
    Por fim caso o animal seja faminto, morrerá, e será feita a eliminação do animal do prado (eh_animal_faminto e
    eliminar_animal).
    """
    lista_pos = obter_posicao_animais(m)        # Criação de uma lista com todas as posições do prado
    for pos in lista_pos:
        animal = obter_animal(m, pos)
        nova_pos = obter_movimento(m, pos)
        aumenta_idade(aumenta_fome(animal))     # Aumento da idade e fome de todos os animais (exceção na fome para as
                                                # presas.
        if eh_predador(animal):                                                             # Se for um predador e a
            if eh_posicao_animal(m, nova_pos) and eh_presa(obter_animal(m, nova_pos)):      # a posição nova for ocupada
                eliminar_animal(m, nova_pos)                                                # por uma presa, reset à
                reset_fome(animal)                                                          # à fome, e eliminação da
                                                                                            #presa.
        mover_animal(m, pos, nova_pos)

        if eh_animal_fertil(animal) and not posicoes_iguais(pos, nova_pos):             # Se for fértil, há a reprodução
            filhote = reproduz_animal(animal)                                           # e inserção do filhote.
            inserir_animal(m, filhote, pos)

        if eh_animal_faminto(animal):                                                   # Se for um animal faminto, há
            eliminar_animal(m, nova_pos)                                                # a eliminação do mesmo animal
                                                                                        # apenas para predadores.
    return m


# 2.2.2

# Auxiliar ---------------------------------------------------------------------------------------------------------- #
def simula_ecossistemas_para_str(prado, indice_geracao):
    """Esta função recebe um prado m, e um índice de geração indice_geracao, e apenas dá print da informação necessária
    sobre o prado, tal como a quantidade de presas vs predadores, indice da geração e o prado para string. É uma
    funçãp auxiliar que serve para encortar o tamanho do código da função simula_ecossitemas."""
    print("Predadores: " + str(obter_numero_predadores(prado)) + " vs" + " Presas: " + str(obter_numero_presas(prado))
          + " (Gen. " + str(indice_geracao) + ")")
    print(prado_para_str(prado))
# ------------------------------------------------------------------------------------------------------------------- #


def simula_ecossistemas(f, g, v):
    """Esta função recebe um ficheiro de texto f, um inteiro nulo ou positivo g, um valor lógico v, e devolve um
    tuplo que contém o número de presas e o número de predadores na geração g. Também realizará print de certos
    prados para string, e informações relevantes. O ficheiro f, é um ficheiro que contém a informação para se criar
    um prado, e abrindo f, para leitura, pode-se depois criar uma constante 'informacoes' que é uma lista de todas
    as linhas do ficheiro. Tendo em conta que no final de cada elemento terá uma mudança de linha, através de um
    map, remove-se todas as mudanças de linhas. De seguida, sabendo que, cada linha contém a informação, primeiro
    altera-se algumas informações tais como a criação dos animais, através dos três primeiros elementos de cada
    linha a partir da segunda, exclusive. Também é necessário criar as posições dos animais através da mesma lógica
    só que desta vez apenas se usa o quarto elemento de cada linha. Com tudo isto é possível a criação de um prado
    (4 argumentos), cria-se o prado através da indexação dos elementos da lista das linhas já alteradas.
    Depois a função pode dar print, através da função auxiliar anterior, de coisas diferentes, ou seja, se o argumento
    v for True, a função dá print a todos os prados em que o número de predadores ou de presas é diferente da
    geração anterior para a próxima (método verboso). Caso v seja False, apenas dá print da primeira e última geração
    correndo todas as outras gerações de forma "escondida" (método quiet). Em qualquer um dos casos a função devolve
    o número de presas e de predadores da última interação num tuplo."""
    with open(f, "r") as ficheiro:
        informacoes = ficheiro.readlines()
        informacoes = list(map(lambda x: eval(x[:-1]), informacoes))

    animais = tuple(map(lambda x: cria_animal(x[0], x[1], x[2]), informacoes[2:]))      # Criação do tuplo de animais.
    posicoes_animais = tuple(map(lambda x: x[3], informacoes[2:]))           # Criação do tuplo de posições de animais.
    prado = cria_prado(informacoes[0], informacoes[1], animais, posicoes_animais)   #Criação do prado com as informações
                                                                                # já trabalhadas.

    for indice_geracao in range(1, g+1):
        predadores_antes = obter_numero_predadores(prado)
        presas_antes = obter_numero_presas(prado)
        geracao(prado)

        if v is False and indice_geracao == g:      # Método quiet.
            simula_ecossistemas_para_str(prado, g)

        elif v:     # Método verboso
            if obter_numero_predadores(prado) != predadores_antes or obter_numero_presas(prado) != presas_antes:
                simula_ecossistemas_para_str(prado, indice_geracao)

    return obter_numero_predadores(prado), obter_numero_presas(prado)       # Presas e predadores finais.
