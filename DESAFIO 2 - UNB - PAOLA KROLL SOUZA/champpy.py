equipes = []
partidas = []

matriz_gols_mandante = []
matriz_gols_sofridos_mandante = []

CAMPOS_ESTATISTICAS = ("PJ", "V", "E", "D", "GP", "GC", "SG", "PTS")

def exibir_titulo(titulo):
    print("\n" + "=" * 68)
    print(titulo.center(68))
    print("=" * 68)

def pausar():
    input("\nPressione ENTER para voltar ao menu...")

def ler_texto(mensagem):
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("Este campo é obrigatório. Tente novamente.")

def ler_gols(mensagem):
    while True:
        entrada = input(mensagem).strip()
        try:
            gols = int(entrada)
            if gols >= 0:
                return gols
            print("A quantidade de gols não pode ser negativa.")
        except ValueError:
            print("Entrada inválida. Digite um número inteiro igual ou maior que zero.")

def ler_opcao_numerica(mensagem):
    try:
        return int(input(mensagem).strip())
    except ValueError:
        return None

def buscar_equipe(codigo, lista_equipes=None):
    if lista_equipes is None:
        lista_equipes = equipes

    codigo_procurado = str(codigo).strip().casefold()
    for equipe in lista_equipes:
        if equipe["codigo"].casefold() == codigo_procurado:
            return equipe
    return None

def buscar_equipe_recursivo(lista_equipes, codigo_procurado, indice_busca=0):
    if indice_busca >= len(lista_equipes):
        return None

    codigo_normalizado = str(codigo_procurado).strip().casefold()
    equipe_atual = lista_equipes[indice_busca]
    if equipe_atual["codigo"].casefold() == codigo_normalizado:
        return equipe_atual

    return buscar_equipe_recursivo(
        lista_equipes, codigo_normalizado, indice_busca + 1
    )

def indice_equipe_por_codigo(codigo):
    codigo_procurado = str(codigo).strip().casefold()
    for indice, equipe in enumerate(equipes):
        if equipe["codigo"].casefold() == codigo_procurado:
            return indice
    return -1

def nome_equipe_atual(codigo):
    equipe = buscar_equipe(codigo)
    return equipe["nome"] if equipe is not None else f"Equipe {codigo}"

def nome_duplicado(nome, codigo_ignorado=None):
    nome_normalizado = nome.strip().casefold()
    for equipe in equipes:
        mesmo_codigo = (
            codigo_ignorado is not None
            and equipe["codigo"].casefold() == str(codigo_ignorado).casefold()
        )
        if not mesmo_codigo and equipe["nome"].casefold() == nome_normalizado:
            return True
    return False

def reconstruir_matrizes_confrontos():
    global matriz_gols_mandante, matriz_gols_sofridos_mandante

    quantidade = len(equipes)
    matriz_gols_mandante = [
        [-1 for _ in range(quantidade)] for _ in range(quantidade)
    ]
    matriz_gols_sofridos_mandante = [
        [-1 for _ in range(quantidade)] for _ in range(quantidade)
    ]

    for partida in partidas:
        indice_mandante = indice_equipe_por_codigo(partida["codigo_mandante"])
        indice_visitante = indice_equipe_por_codigo(partida["codigo_visitante"])

        if indice_mandante != -1 and indice_visitante != -1:
            matriz_gols_mandante[indice_mandante][indice_visitante] = (
                partida["gols_mandante"]
            )
            matriz_gols_sofridos_mandante[indice_mandante][indice_visitante] = (
                partida["gols_visitante"]
            )

def cadastrar_equipe():
    exibir_titulo("CADASTRO DE EQUIPE")

    codigo = ler_texto("Código da equipe: ")
    if buscar_equipe(codigo) is not None:
        print("Já existe uma equipe cadastrada com esse código.")
        return

    nome = ler_texto("Nome da equipe: ")
    if nome_duplicado(nome):
        print("Já existe uma equipe com esse nome (ignorando maiúsculas/minúsculas).")
        return

    cidade = ler_texto("Cidade de origem: ")
    treinador = ler_texto("Nome do treinador: ")

    nova_equipe = {
        "codigo": codigo,
        "nome": nome,
        "cidade": cidade,
        "treinador": treinador,
        "PJ": 0,
        "V": 0,
        "E": 0,
        "D": 0,
        "GP": 0,
        "GC": 0,
        "SG": 0,
        "PTS": 0,
    }
    equipes.append(nova_equipe)
    reconstruir_matrizes_confrontos()
    print(f"Equipe '{nome}' cadastrada com sucesso!")

def listar_equipes(lista_equipes=None):
    if lista_equipes is None:
        lista_equipes = equipes

    exibir_titulo("EQUIPES CADASTRADAS")
    if not lista_equipes:
        print("Ainda não existem equipes cadastradas.")
        return

    for equipe in lista_equipes:
        print(
            f"Código: {equipe['codigo']} | Equipe: {equipe['nome']} | "
            f"Cidade: {equipe['cidade']} | Treinador: {equipe['treinador']}"
        )

def alterar_cadastro_equipe():
    exibir_titulo("ALTERAÇÃO DE CADASTRO DE EQUIPE")
    if not equipes:
        print("Não há equipes cadastradas para alterar.")
        return

    listar_equipes()
    codigo = ler_texto("Informe o código da equipe que deseja alterar: ")
    equipe = buscar_equipe(codigo)
    if equipe is None:
        print("Não foi encontrada uma equipe com esse código.")
        return

    while True:
        print(f"\nEquipe selecionada: {equipe['nome']} (código fixo: {equipe['codigo']})")
        print("1 - Alterar nome")
        print("2 - Alterar cidade")
        print("3 - Alterar treinador")
        print("0 - Finalizar alterações")
        opcao = ler_opcao_numerica("Selecione o dado que deseja modificar: ")

        match opcao:
            case 1:
                novo_nome = ler_texto("Novo nome da equipe: ")
                if nome_duplicado(novo_nome, equipe["codigo"]):
                    print("Esse nome já está sendo utilizado por outra equipe.")
                else:
                    equipe["nome"] = novo_nome
                    print("Nome atualizado com sucesso.")
            case 2:
                equipe["cidade"] = ler_texto("Nova cidade de origem: ")
                print("Cidade atualizada com sucesso.")
            case 3:
                equipe["treinador"] = ler_texto("Novo nome do treinador: ")
                print("Treinador atualizado com sucesso.")
            case 0:
                print("Alterações finalizadas. O código identificador foi preservado.")
                break
            case _:
                print("Opção inválida. Escolha uma das opções apresentadas.")

def excluir_equipe():
    exibir_titulo("EXCLUSÃO DE EQUIPE")
    if not equipes:
        print("Não há equipes cadastradas para excluir.")
        return

    listar_equipes()
    codigo = ler_texto("Informe o código da equipe que deseja excluir: ")
    equipe = buscar_equipe(codigo)
    if equipe is None:
        print("Não foi encontrada uma equipe com esse código.")
        return

    participou_de_partida = any(
        partida["codigo_mandante"].casefold() == equipe["codigo"].casefold()
        or partida["codigo_visitante"].casefold() == equipe["codigo"].casefold()
        for partida in partidas
    )
    if equipe["PJ"] > 0 or participou_de_partida:
        print("Exclusão não permitida: a equipe já participou de uma partida.")
        return

    confirmacao = input(
        f"Confirma a exclusão de '{equipe['nome']}'? Digite S para confirmar: "
    ).strip().casefold()
    if confirmacao not in ("s", "sim"):
        print("Exclusão cancelada.")
        return

    equipes.remove(equipe)
    reconstruir_matrizes_confrontos()
    print(f"Equipe '{equipe['nome']}' excluída com sucesso.")

def atualizar_estatisticas(equipe_mandante, equipe_visitante,
                           gols_mandante, gols_visitante):
    equipe_mandante["PJ"] += 1
    equipe_visitante["PJ"] += 1

    equipe_mandante["GP"] += gols_mandante
    equipe_mandante["GC"] += gols_visitante
    equipe_visitante["GP"] += gols_visitante
    equipe_visitante["GC"] += gols_mandante

    if gols_mandante > gols_visitante:
        equipe_mandante["V"] += 1
        equipe_mandante["PTS"] += 3
        equipe_visitante["D"] += 1
    elif gols_mandante < gols_visitante:
        equipe_visitante["V"] += 1
        equipe_visitante["PTS"] += 3
        equipe_mandante["D"] += 1
    else:
        equipe_mandante["E"] += 1
        equipe_visitante["E"] += 1
        equipe_mandante["PTS"] += 1
        equipe_visitante["PTS"] += 1

    equipe_mandante["SG"] = equipe_mandante["GP"] - equipe_mandante["GC"]
    equipe_visitante["SG"] = equipe_visitante["GP"] - equipe_visitante["GC"]

def registrar_partida():
    exibir_titulo("REGISTRO DE PARTIDA")
    if len(equipes) < 2:
        print("É necessário cadastrar pelo menos duas equipes antes de registrar uma partida.")
        return

    listar_equipes()
    codigo_mandante = ler_texto("\nCódigo da equipe mandante: ")
    equipe_mandante = buscar_equipe(codigo_mandante)
    if equipe_mandante is None:
        print("Equipe mandante não encontrada.")
        return

    codigo_visitante = ler_texto("Código da equipe visitante: ")
    equipe_visitante = buscar_equipe(codigo_visitante)
    if equipe_visitante is None:
        print("Equipe visitante não encontrada.")
        return

    if equipe_mandante["codigo"].casefold() == equipe_visitante["codigo"].casefold():
        print("Uma equipe não pode enfrentar a si mesma.")
        return

    indice_mandante = indice_equipe_por_codigo(equipe_mandante["codigo"])
    indice_visitante = indice_equipe_por_codigo(equipe_visitante["codigo"])

    if matriz_gols_mandante[indice_mandante][indice_visitante] != -1:
        print("Esse confronto, com esse mesmo mando de campo, já foi registrado.")
        print("O confronto com mando invertido pode ser registrado separadamente.")
        return

    gols_mandante = ler_gols(f"Gols de {equipe_mandante['nome']}: ")
    gols_visitante = ler_gols(f"Gols de {equipe_visitante['nome']}: ")

    nova_partida = {
        "codigo_mandante": equipe_mandante["codigo"],
        "codigo_visitante": equipe_visitante["codigo"],
        "gols_mandante": gols_mandante,
        "gols_visitante": gols_visitante,
    }
    partidas.append(nova_partida)
    atualizar_estatisticas(
        equipe_mandante, equipe_visitante, gols_mandante, gols_visitante
    )
    reconstruir_matrizes_confrontos()

    print("\nPartida registrada com sucesso!")
    print(
        f"{equipe_mandante['nome']} {gols_mandante} x "
        f"{gols_visitante} {equipe_visitante['nome']}"
    )

def consultar_equipe():
    exibir_titulo("CONSULTA DE EQUIPE")
    codigo = ler_texto("Informe o código da equipe: ")
    equipe = buscar_equipe(codigo)

    if equipe is None:
        print("Não foi encontrada uma equipe com esse código.")
        return

    print("\n----------------------------------------")
    print("          DESEMPENHO DA EQUIPE          ")
    print("----------------------------------------")
    print(f"Código: {equipe['codigo']}")
    print(f"Equipe: {equipe['nome']}")
    print(f"Cidade: {equipe['cidade']}")
    print(f"Treinador: {equipe['treinador']}")
    print("----------------------------------------")
    print(f"Partidas jogadas: {equipe['PJ']}")
    print(f"Vitórias: {equipe['V']}")
    print(f"Empates: {equipe['E']}")
    print(f"Derrotas: {equipe['D']}")
    print("----------------------------------------")
    print(f"Gols marcados: {equipe['GP']}")
    print(f"Gols sofridos: {equipe['GC']}")
    print(f"Saldo de gols: {equipe['SG']:+d}")
    print(f"Pontos conquistados: {equipe['PTS']}")
    print("----------------------------------------")

def listar_resultados():
    exibir_titulo("RESULTADOS REGISTRADOS")
    if not partidas:
        print("Nenhuma partida foi registrada até o momento.")
        return

    for numero, partida in enumerate(partidas, start=1):
        mandante = nome_equipe_atual(partida["codigo_mandante"])
        visitante = nome_equipe_atual(partida["codigo_visitante"])
        print(
            f"{numero:>2}. {mandante} {partida['gols_mandante']} x "
            f"{partida['gols_visitante']} {visitante}"
        )


def gerar_classificacao(lista_equipes=None):
    if lista_equipes is None:
        lista_equipes = equipes

    return sorted(
        lista_equipes,
        key=lambda equipe: (
            -equipe["PTS"],
            -equipe["V"],
            -equipe["SG"],
            -equipe["GP"],
            equipe["nome"].casefold(),
        ),
    )


def exibir_classificacao():
    exibir_titulo("CLASSIFICAÇÃO DO CAMPEONATO")
    classificacao = gerar_classificacao()
    if not classificacao:
        print("Não existem equipes cadastradas para gerar a classificação.")
        return

    cabecalho = (
        f"{'Pos.':<5} {'Equipe':<24} {'PJ':>3} {'V':>3} {'E':>3} "
        f"{'D':>3} {'GP':>4} {'GC':>4} {'SG':>5} {'PTS':>5}"
    )
    print(cabecalho)
    print("-" * len(cabecalho))

    for posicao, equipe in enumerate(classificacao, start=1):
        print(
            f"{str(posicao) + 'º':<5} "
            f"{equipe['nome'][:24]:<24} "
            f"{equipe['PJ']:>3} "
            f"{equipe['V']:>3} "
            f"{equipe['E']:>3} "
            f"{equipe['D']:>3} "
            f"{equipe['GP']:>4} "
            f"{equipe['GC']:>4} "
            f"{equipe['SG']:+5d} "
            f"{equipe['PTS']:>5}"
        )
    print("-" * len(cabecalho))

def totais_gols_por_partida(lista_partidas=None):
    if lista_partidas is None:
        lista_partidas = partidas
    return [
        partida["gols_mandante"] + partida["gols_visitante"]
        for partida in lista_partidas
    ]


def somar_gols_recursivo(lista_gols, indice=0):
    if indice >= len(lista_gols):
        return 0
    return lista_gols[indice] + somar_gols_recursivo(lista_gols, indice + 1)


def contar_empates_recursivo(lista_partidas, indice=0):
    if indice >= len(lista_partidas):
        return 0
    partida = lista_partidas[indice]
    empate = int(partida["gols_mandante"] == partida["gols_visitante"])
    return empate + contar_empates_recursivo(lista_partidas, indice + 1)


def resumo_campeonato():
    total_equipes = len(equipes)
    total_partidas = len(partidas)
    total_gols = somar_gols_recursivo(totais_gols_por_partida())
    total_empates = contar_empates_recursivo(partidas)
    partidas_com_vencedor = total_partidas - total_empates

    exibir_titulo("RESUMO GERAL DO CAMPEONATO")
    print(f"Quantidade de equipes cadastradas: {total_equipes}")
    print(f"Quantidade de partidas realizadas: {total_partidas}")
    print(f"Quantidade total de gols marcados: {total_gols}")

    if total_partidas > 0:
        print(f"Média de gols por partida: {total_gols / total_partidas:.2f}")
    else:
        print("Média de gols por partida: ainda não há partidas para o cálculo.")

    print(f"Partidas terminadas em empate: {total_empates}")
    print(f"Partidas com vencedor: {partidas_com_vencedor}")


def exibir_uma_matriz(titulo, matriz):
    print(f"\n{titulo}")
    largura = max(10, max(len(equipe["codigo"]) for equipe in equipes) + 2)
    largura_linha = max(
        20,
        max(len(f"{equipe['codigo']} - {equipe['nome']}") for equipe in equipes),
    )
    print(f"{'MANDANTE / VISITANTE':<{largura_linha}}", end="")
    for equipe in equipes:
        print(f"{equipe['codigo']:>{largura}}", end="")
    print()
    print("-" * (largura_linha + largura * len(equipes)))

    for indice_linha, equipe_mandante in enumerate(equipes):
        rotulo = f"{equipe_mandante['codigo']} - {equipe_mandante['nome']}"
        print(f"{rotulo:<{largura_linha}}", end="")
        for indice_coluna in range(len(equipes)):
            print(f"{matriz[indice_linha][indice_coluna]:>{largura}}", end="")
        print()


def exibir_matriz_confrontos():
    exibir_titulo("MATRIZES DE CONFRONTOS")
    if not equipes:
        print("Cadastre equipes para visualizar as matrizes de confrontos.")
        return

    reconstruir_matrizes_confrontos()
    exibir_uma_matriz(
        "MATRIZ 1 - GOLS MARCADOS PELO MANDANTE",
        matriz_gols_mandante,
    )
    exibir_uma_matriz(
        "MATRIZ 2 - GOLS SOFRIDOS PELO MANDANTE (GOLS DO VISITANTE)",
        matriz_gols_sofridos_mandante,
    )
    print("\n-1 indica que não existe resultado registrado naquela posição.")
    print("As linhas representam mandantes; as colunas representam visitantes.")

def calcular_aproveitamento(equipe):
    pontos_possiveis = equipe["PJ"] * 3
    if pontos_possiveis == 0:
        return 0.0
    return (equipe["PTS"] / pontos_possiveis) * 100

def melhor_equipe_por_indicador(lista_equipes, chave, maior=True):
    if not lista_equipes:
        return None

    if maior:
        ordenadas = sorted(
            lista_equipes,
            key=lambda equipe: (-equipe[chave], equipe["nome"].casefold()),
        )
    else:
        ordenadas = sorted(
            lista_equipes,
            key=lambda equipe: (equipe[chave], equipe["nome"].casefold()),
        )
    return ordenadas[0]

def melhor_defesa():
    equipes_com_partidas = [equipe for equipe in equipes if equipe["PJ"] > 0]
    if not equipes_com_partidas:
        return None

    return sorted(
        equipes_com_partidas,
        key=lambda equipe: (
            equipe["GC"] / equipe["PJ"],
            equipe["nome"].casefold(),
        ),
    )[0]


def maior_saldo_positivo():
    equipes_com_saldo_positivo = [equipe for equipe in equipes if equipe["SG"] > 0]
    if not equipes_com_saldo_positivo:
        return None
    return melhor_equipe_por_indicador(equipes_com_saldo_positivo, "SG")


def ordenar_partidas_por_criterio(lista_partidas, criterio):
    def chave(partida):
        nome_mandante = nome_equipe_atual(partida["codigo_mandante"])
        nome_visitante = nome_equipe_atual(partida["codigo_visitante"])
        par_nomes = tuple(sorted((nome_mandante.casefold(), nome_visitante.casefold())))

        if criterio == "gols":
            valor = partida["gols_mandante"] + partida["gols_visitante"]
        else:
            valor = abs(partida["gols_mandante"] - partida["gols_visitante"])
        return (-valor, par_nomes, nome_mandante.casefold(), nome_visitante.casefold())

    return sorted(lista_partidas, key=chave)


def analise_estatistica_avancada():
    exibir_titulo("ANÁLISE ESTATÍSTICA DE DESEMPENHO")
    if not equipes:
        print("Não há equipes cadastradas para realizar a análise.")
        print("Média de gols por partida: não disponível.")
        print("Maior goleada: não disponível.")
        print("Melhor ataque: não disponível.")
        print("Melhor defesa: não disponível.")
        print("Maior saldo positivo: não disponível.")
        print("Maior aproveitamento: não disponível.")
        print("Percentual de empates: não disponível.")
        print("Total de gols: 0")
        return

    total_partidas = len(partidas)
    total_gols = sum(totais_gols_por_partida())
    total_empates = contar_empates_recursivo(partidas)

    if total_partidas == 0:
        print("Ainda não existem partidas registradas.")
        print("Média de gols por partida: não disponível.")
        print("Maior goleada: não disponível.")
        print("Melhor ataque: não disponível.")
        print("Melhor defesa: não disponível.")
        print("Maior saldo positivo: não disponível.")
        print("Maior aproveitamento: não disponível.")
        print("Percentual de empates: não disponível.")
        print("Total de gols: 0")
        return

    media_gols = total_gols / total_partidas
    percentual_empates = (total_empates / total_partidas) * 100
    melhor_ataque = melhor_equipe_por_indicador(equipes, "GP")
    defesa = melhor_defesa()
    maior_saldo = maior_saldo_positivo()
    melhor_aproveitamento = sorted(
        equipes,
        key=lambda equipe: (
            -calcular_aproveitamento(equipe), equipe["nome"].casefold()
        ),
    )[0]
    maior_goleada = ordenar_partidas_por_criterio(partidas, "diferenca")[0]

    print(f"Média de gols por partida: {media_gols:.2f}")
    diferenca = abs(
        maior_goleada["gols_mandante"] - maior_goleada["gols_visitante"]
    )
    print(
        "Maior goleada: "
        f"{nome_equipe_atual(maior_goleada['codigo_mandante'])} "
        f"{maior_goleada['gols_mandante']} x {maior_goleada['gols_visitante']} "
        f"{nome_equipe_atual(maior_goleada['codigo_visitante'])} "
        f"(diferença de {diferenca} gol(s))"
    )
    print(f"Melhor ataque: {melhor_ataque['nome']} ({melhor_ataque['GP']} gols)")

    if defesa is None:
        print("Melhor defesa: não há equipes com partidas disputadas.")
    else:
        media_defesa = defesa["GC"] / defesa["PJ"]
        print(
            f"Melhor defesa: {defesa['nome']} "
            f"({media_defesa:.2f} gol(s) sofrido(s) por partida)"
        )

    if maior_saldo is None:
        print("Maior saldo de gols: nenhuma equipe possui saldo positivo.")
    else:
        print(f"Maior saldo de gols: {maior_saldo['nome']} ({maior_saldo['SG']:+d})")

    print(
        f"Maior aproveitamento: {melhor_aproveitamento['nome']} "
        f"({calcular_aproveitamento(melhor_aproveitamento):.2f}%)"
    )
    print(f"Percentual de empates: {percentual_empates:.2f}%")
    print(f"Total de gols: {total_gols}")
    print("\nEm caso de empate, foi aplicado o critério alfabético do nome da equipe.")

def gerar_ranking_aproveitamento(lista_equipes=None):
    if lista_equipes is None:
        lista_equipes = equipes

    equipes_ativas = [equipe for equipe in lista_equipes if equipe["PJ"] > 0]
    return sorted(
        equipes_ativas,
        key=lambda equipe: (
            -calcular_aproveitamento(equipe),
            -equipe["V"],
            -equipe["SG"],
            equipe["nome"].casefold(),
        ),
    )

def exibir_ranking_aproveitamento():
    exibir_titulo("RANKING DE APROVEITAMENTO")
    ranking = gerar_ranking_aproveitamento()
    if not ranking:
        print("Nenhuma equipe disputou partidas; o ranking ainda não pode ser gerado.")
        return

    cabecalho = (
        f"{'Pos.':<5} {'Código':<12} {'Equipe':<24} "
        f"{'PJ':>4} {'PTS':>5} {'Aprov.':>9}"
    )
    print(cabecalho)
    print("-" * len(cabecalho))
    for posicao, equipe in enumerate(ranking, start=1):
        print(
            f"{str(posicao) + 'º':<5} "
            f"{equipe['codigo']:<12} "
            f"{equipe['nome'][:24]:<24} "
            f"{equipe['PJ']:>4} "
            f"{equipe['PTS']:>5} "
            f"{calcular_aproveitamento(equipe):>8.2f}%"
        )
    print("-" * len(cabecalho))
    print("Desempate: aproveitamento, vitórias, saldo de gols e nome da equipe.")

def executar_busca_recursiva():
    exibir_titulo("BUSCA RECURSIVA DE EQUIPE")
    codigo = ler_texto("Informe o código que deseja localizar: ")

    resultado_convencional = buscar_equipe(codigo)
    resultado_recursivo = buscar_equipe_recursivo(equipes, codigo, 0)

    if resultado_recursivo is None:
        print("Busca recursiva: nenhuma equipe encontrada (retorno None).")
    else:
        print(
            "Busca recursiva: equipe encontrada - "
            f"{resultado_recursivo['codigo']} | {resultado_recursivo['nome']}"
        )

    if resultado_convencional is None:
        print("Busca convencional: nenhuma equipe encontrada (retorno None).")
    else:
        print(
            "Busca convencional: equipe encontrada - "
            f"{resultado_convencional['codigo']} | {resultado_convencional['nome']}"
        )

    if resultado_convencional is resultado_recursivo:
        print("Comparação: os dois métodos retornaram o mesmo resultado.")
    else:
        print("Comparação: os métodos retornaram resultados diferentes.")


def calcular_total_gols_por_recursao():
    exibir_titulo("CÁLCULO RECURSIVO DE GOLS")
    lista_gols = totais_gols_por_partida()

    total_convencional = 0
    for gols_partida in lista_gols:
        total_convencional += gols_partida

    total_recursivo = somar_gols_recursivo(lista_gols, 0)

    print(f"Gols de cada partida: {lista_gols}")
    print(f"Total por repetição convencional: {total_convencional}")
    print(f"Total por recursividade: {total_recursivo}")
    if total_convencional == total_recursivo:
        print("Conferência: os dois métodos apresentaram o mesmo total de gols.")
    else:
        print("Atenção: os resultados dos métodos não coincidem.")

def contar_resultados_por_mando():
    vitorias_mandantes = 0
    vitorias_visitantes = 0
    empates = 0

    for partida in partidas:
        gols_mandante = partida["gols_mandante"]
        gols_visitante = partida["gols_visitante"]
        if gols_mandante > gols_visitante:
            vitorias_mandantes += 1
        elif gols_mandante < gols_visitante:
            vitorias_visitantes += 1
        else:
            empates += 1

    return vitorias_mandantes, vitorias_visitantes, empates


def exibir_indicadores_gerenciais(total_partidas):
    print("\nINDICADORES DE DESEMPENHO")
    if not equipes:
        print("Equipe líder da classificação: não disponível (não há equipes cadastradas).")
        print("Melhor ataque: não disponível (não há equipes cadastradas).")
        print("Melhor defesa: não disponível (não há equipes cadastradas).")
        print("Maior aproveitamento: não disponível (não há equipes cadastradas).")
        return

    if total_partidas == 0:
        print("Equipe líder da classificação: não disponível (nenhuma partida registrada).")
        print("Melhor ataque: não há resultados para avaliar.")
        print("Melhor defesa: não há equipes com partidas disputadas.")
        print("Maior aproveitamento: não há resultados para avaliar.")
        return

    lider = gerar_classificacao()[0]
    ataque = melhor_equipe_por_indicador(equipes, "GP")
    defesa = melhor_defesa()
    aproveitamento = sorted(
        equipes,
        key=lambda equipe: (
            -calcular_aproveitamento(equipe), equipe["nome"].casefold()
        ),
    )[0]

    print(f"Equipe líder da classificação: {lider['nome']}")
    print(f"Equipe com melhor ataque: {ataque['nome']} ({ataque['GP']} gols)")
    if defesa is None:
        print("Equipe com melhor defesa: não disponível.")
    else:
        media_sofrida = defesa["GC"] / defesa["PJ"]
        print(
            f"Equipe com melhor defesa: {defesa['nome']} "
            f"({media_sofrida:.2f} gol(s) sofrido(s) por partida)"
        )
    print(
        f"Equipe com maior aproveitamento: {aproveitamento['nome']} "
        f"({calcular_aproveitamento(aproveitamento):.2f}%)"
    )

def exibir_partidas_destaque_gerencial():
    print("\nPARTIDAS EM DESTAQUE")
    if not partidas:
        print("Partida com maior quantidade de gols: não disponível.")
        print("Partida com maior diferença de gols: não disponível.")
        return

    partida_mais_gols = ordenar_partidas_por_criterio(partidas, "gols")[0]
    total_mais_gols = (
        partida_mais_gols["gols_mandante"] + partida_mais_gols["gols_visitante"]
    )
    print(
        "Partida com maior quantidade de gols: "
        f"{nome_equipe_atual(partida_mais_gols['codigo_mandante'])} "
        f"{partida_mais_gols['gols_mandante']} x "
        f"{partida_mais_gols['gols_visitante']} "
        f"{nome_equipe_atual(partida_mais_gols['codigo_visitante'])} "
        f"({total_mais_gols} gols)"
    )

    partida_maior_diferenca = ordenar_partidas_por_criterio(
        partidas, "diferenca"
    )[0]
    diferenca = abs(
        partida_maior_diferenca["gols_mandante"]
        - partida_maior_diferenca["gols_visitante"]
    )
    print(
        "Partida com maior diferença de gols: "
        f"{nome_equipe_atual(partida_maior_diferenca['codigo_mandante'])} "
        f"{partida_maior_diferenca['gols_mandante']} x "
        f"{partida_maior_diferenca['gols_visitante']} "
        f"{nome_equipe_atual(partida_maior_diferenca['codigo_visitante'])} "
        f"(diferença de {diferenca} gol(s))"
    )

def gerar_relatorio_consolidado():
    exibir_titulo("RELATÓRIO GERENCIAL CONSOLIDADO")

    total_equipes = len(equipes)
    total_partidas = len(partidas)
    total_gols = sum(totais_gols_por_partida())
    vitorias_mandantes, vitorias_visitantes, total_empates = (
        contar_resultados_por_mando()
    )

    print(f"Quantidade total de equipes cadastradas: {total_equipes}")
    print(f"Quantidade total de partidas realizadas: {total_partidas}")
    print(f"Quantidade total de gols marcados: {total_gols}")
    if total_partidas > 0:
        print(f"Média de gols por partida: {total_gols / total_partidas:.2f}")
    else:
        print("Média de gols por partida: não disponível (nenhuma partida registrada).")

    print(f"Quantidade de vitórias dos mandantes: {vitorias_mandantes}")
    print(f"Quantidade de vitórias dos visitantes: {vitorias_visitantes}")
    print(f"Quantidade de empates: {total_empates}")

    exibir_indicadores_gerenciais(total_partidas)
    exibir_partidas_destaque_gerencial()
    print("\nOs cálculos consideram exclusivamente os resultados registrados.")

def exibir_menu():
    print("\n" + "=" * 68)
    print("CHAMPPY | MENU PRINCIPAL".center(68))
    print("=" * 68)
    print("1  - Cadastrar equipe")
    print("2  - Listar equipes")
    print("3  - Registrar partida")
    print("4  - Consultar equipe")
    print("5  - Consultar resultados")
    print("6  - Exibir classificação")
    print("7  - Consultar resumo do campeonato")
    print("8  - Alterar cadastro de equipe")
    print("9  - Excluir equipe")
    print("10 - Visualizar matriz de confrontos")
    print("11 - Consultar análise estatística")
    print("12 - Consultar ranking de aproveitamento")
    print("13 - Realizar busca recursiva")
    print("14 - Calcular total de gols por recursão")
    print("15 - Gerar relatório consolidado")
    print("0  - Encerrar aplicação")
    print("-" * 68)

def main():
    exibir_titulo("CHAMPPY - SISTEMA DE GERENCIAMENTO DE CAMPEONATOS")
    print("Bem-vindo ao sistema de gerenciamento de campeonatos esportivos!")

    while True:
        exibir_menu()
        opcao = ler_opcao_numerica("Informe a opção desejada: ")

        if opcao is None:
            print("Opção inválida. Digite o número de uma opção do menu.")
            continue

        match opcao:
            case 1:
                cadastrar_equipe()
                pausar()
            case 2:
                listar_equipes()
                pausar()
            case 3:
                registrar_partida()
                pausar()
            case 4:
                consultar_equipe()
                pausar()
            case 5:
                listar_resultados()
                pausar()
            case 6:
                exibir_classificacao()
                pausar()
            case 7:
                resumo_campeonato()
                pausar()
            case 8:
                alterar_cadastro_equipe()
                pausar()
            case 9:
                excluir_equipe()
                pausar()
            case 10:
                exibir_matriz_confrontos()
                pausar()
            case 11:
                analise_estatistica_avancada()
                pausar()
            case 12:
                exibir_ranking_aproveitamento()
                pausar()
            case 13:
                executar_busca_recursiva()
                pausar()
            case 14:
                calcular_total_gols_por_recursao()
                pausar()
            case 15:
                gerar_relatorio_consolidado()
                pausar()
            case 0:
                print("Aplicação encerrada. Obrigado por utilizar o ChampPy!")
                break
            case _:
                print("Opção inexistente. Selecione uma opção apresentada no menu.")
                pausar()

if __name__ == "__main__":
    main()