import random

class Mensagens:
    ERRO_NIVEL_INVALIDO = "O nível tem de estar entre 1 e 100."
    ERRO_NIVEL_MAX = "O nível máximo é 100."
    ERRO_POKEMON_NAO_ENCONTRADO = "O Pokémon não existe."
    ERRO_EQUIPA_CHEIA = "A equipa está cheia."
    ERRO_EQUIPA_VAZIA = "A equipa está vazia."
    ERRO_POSICAO_INVALIDA = "Posição inválida."
    ERRO_NOME_INVALIDO = "Nome inválido."
    ERRO_NOME_DUPLICADO = "Já existe um treinador com esse nome."
    ERRO_TREINADOR_NAO_ENCONTRADO = "O treinador não existe."
    ERRO_TREINADORES_IGUAIS = "Um treinador não pode batalhar contra si próprio."
    ERRO_SEM_TREINADORES = "Não existem treinadores."
    ERRO_EQUIPAS_VAZIAS = "Todas as equipas estão vazias."

    ERRO_OPCAO_INVALIDA = "Opção inválida."
    ERRO_FICHEIRO_INVALIDO = "Ficheiro inválido."

    PEDIDO_OPCAO = "> "
    PEDIDO_FICHEIRO = "Ficheiro: "
    PEDIDO_NOME = "Nome: "
    PEDIDO_TREINADOR = "Treinador: "
    PEDIDO_FILTRO = "Filtro: "
    PEDIDO_POSICAO = "Posição: "

    REPRESENTACAO_POKEMON = "{nome} (Nível: {nivel})"
    REPRESENTACAO_TREINADOR = "Treinador {nome} (Vitórias: {vitorias})"
    CAPTURA_SUCESSO = "Capturou um {pokemon}!"
    BATALHA_VITORIA = "{vencedor} venceu a batalha!"
    BATALHA_EMPATE = "Empate..."


# Opções dos menus (T7-T10)

OPCOES_PRINCIPAL = (
    "Menu de treinador",
    "Gerir estádio Pokémon",
    "Estatísticas"
)

OPCOES_GESTAO = (
    "Listar treinadores",
    "Adicionar treinador",
    "Carregar treinadores",
    "Gravar treinadores"
)

OPCOES_TREINADOR = (
    "Ver equipa",
    "Capturar Pokémon",
    "Remover da equipa",
    "Batalhar"
)

OPCOES_ESTATISTICAS = (
    "Top 10",
    "Média de vitórias",
    "Equipa mais experiente",
    "Pokémon mais comum",
    "Distribuição de tipos"
)


# Escreva aqui as classes Pokemon, Pokedex, Treinador e EstadioPokemon (T1-T6)

# ===== T1 Pokemon =====
class Pokemon:
    def __init__(self, nome, tipos, nivel):
        if not isinstance(nivel, int) or nivel <= 0 or nivel > 100:
            raise ValueError(Mensagens.ERRO_NIVEL_INVALIDO)
        self.__nome = nome  # str
        self.__tipos = tipos # tuplo com 1 ou 2 str
        self.__nivel = nivel # int de 1 a 100


    @property
    def nome(self):
        return self.__nome

    @property
    def tipos(self):
        return self.__tipos

    @property
    def nivel(self):
        return self.__nivel

    def subir_nivel(self):
        if self.__nivel == 100:
            raise ValueError(Mensagens.ERRO_NIVEL_MAX)
        else:
            self.__nivel += 1

    def __str__(self):
        return (Mensagens.REPRESENTACAO_POKEMON.format(nome=self.nome, nivel=self.nivel))

    def __eq__(self, other):
        if not isinstance(other, Pokemon):
            return False
        return self.__nome == other.nome and self.__nivel == other.nivel

# ===== T2 Pokedex =====
class Pokedex:
    def __init__(self, ficheiro=None):
        self.__especies = {}
        if ficheiro is not None:
            self.carregar_pokemon(ficheiro)

    @property
    def especies(self):
        lista = []
        for nome in self.__especies:
            lista.append(nome)
        return tuple(lista)

    def carregar_pokemon(self, ficheiro):
        ficheiro = open(ficheiro, "r", encoding="utf-8")
        for linha in ficheiro:
            linha = linha.strip()
            if linha != "":
                partes = linha.split(",")
                nome = partes[0]
                tipos = tuple(partes[1:])
                self.__especies[nome] = tipos
        ficheiro.close()

    def gerar_pokemon(self, nome, nivel):
        if nome not in self.__especies:
            raise ValueError(Mensagens.ERRO_POKEMON_NAO_ENCONTRADO)
        tipos = self.__especies[nome]
        novo = Pokemon(nome, tipos, nivel)
        return novo

    def gerar_pokemon_aleatorio(self):
        especies = self.especies
        posicao = int(random.random() * len(especies))
        nome = especies[posicao]
        nivel = int(random.random() ** 2 * 100) + 1

        return self.gerar_pokemon(nome, nivel)

# ===== T3 Treinador =====
MAX_EQUIPA = 6
class Treinador:
    def __init__(self, nome, vitorias = 0):
        self.__nome = nome
        self.__vitorias = vitorias
        self.__equipa = []

    @property
    def nome(self):
        return self.__nome

    @property
    def vitorias(self):
        return self.__vitorias

    @property
    def equipa(self):
        return tuple(self.__equipa)

    @property
    def experiencia_equipa(self):
        total = 0
        for pokemon in self.__equipa:
            total += pokemon.nivel
        return total

    def capturar_pokemon(self, pokemon):
        if len(self.__equipa) >= MAX_EQUIPA:
            raise ValueError(Mensagens.ERRO_EQUIPA_CHEIA)
        self.__equipa.append(pokemon)

    def remover_da_equipa(self, posicao):
        if posicao < 0 or posicao >= len(self.__equipa):
            raise ValueError(Mensagens.ERRO_POSICAO_INVALIDA)
        pokemon = self.__equipa[posicao]
        del self.__equipa[posicao]
        return pokemon

    def vencer_batalha(self):
        self.__vitorias += 1
        for pokemon in self.__equipa:
            if pokemon.nivel < 100:
                pokemon.subir_nivel()

    def __str__(self):
        return Mensagens.REPRESENTACAO_TREINADOR.format(nome=self.__nome, vitorias=self.__vitorias)

    def __eq__(self, other):
        if not isinstance(other, Treinador):
            return False
        return self.__nome == other.nome


# ===== T4 EstadioPokemon =====
class EstadioPokemon:
    def __init__(self, nome):
        self.__nome = nome
        self.__treinadores = []

    @property
    def nome(self):
        return self.__nome

    @property
    def treinadores(self):
        return tuple(self.__treinadores)

    def adicionar_treinador(self, nome):
        if nome == "" or "," in nome:
            raise ValueError(Mensagens.ERRO_NOME_INVALIDO)
        for treinador in self.__treinadores:
            if treinador.nome == nome:
                raise ValueError(Mensagens.ERRO_NOME_DUPLICADO)
        novo = Treinador(nome)
        self.__treinadores.append(novo)
        return novo

    def obter_treinador(self, nome):
        for treinador in self.__treinadores:
            if treinador.nome == nome:
                return treinador
        raise ValueError(Mensagens.ERRO_TREINADOR_NAO_ENCONTRADO)

    def batalhar(self, nome1, nome2):
        if nome1 == nome2:
            raise ValueError(Mensagens.ERRO_TREINADORES_IGUAIS)
        treinador_1 = self.obter_treinador(nome1)
        treinador_2 = self.obter_treinador(nome2)
        if len(treinador_1.equipa) == 0 or len(treinador_2.equipa) == 0:
            raise ValueError(Mensagens.ERRO_EQUIPA_VAZIA)

        if treinador_1.experiencia_equipa > treinador_2.experiencia_equipa:
            treinador_1.vencer_batalha()
            return treinador_1
        if treinador_2.experiencia_equipa > treinador_1.experiencia_equipa:
            treinador_2.vencer_batalha()
            return treinador_2
        return None

# ===== T5 Ficheiros =====
    def gravar_treinadores(self, ficheiro):
        ficheiro = open(ficheiro, "w", encoding="utf-8")
        for treinador in self.__treinadores:
            ficheiro.write(f"T,{treinador.nome},{treinador.vitorias}\n")
            for pokemon in treinador.equipa:
                ficheiro.write(f"P,{pokemon.nome},{pokemon.nivel}\n")
        ficheiro.close()

    def carregar_treinadores(self, ficheiro, pokedex):
        linhas = []
        ficheiro = open(ficheiro, "r", encoding="utf-8")
        for linha in ficheiro:
            linhas.append(linha.strip())
        ficheiro.close()

        novos = []
        for linha in linhas:
            if linha != "":
                campos = linha.split(",")
                if len(campos) != 3:
                    raise ValueError(Mensagens.ERRO_FICHEIRO_INVALIDO)

                if campos[0] == "T":
                    nome = campos[1]
                    vitorias = int(campos[2])
                    if nome == "" or vitorias < 0:
                        raise ValueError(Mensagens.ERRO_FICHEIRO_INVALIDO)
                    for treinador in self.__treinadores:
                        if treinador.nome == nome:
                            raise ValueError(Mensagens.ERRO_FICHEIRO_INVALIDO)
                    for treinador in novos:
                        if treinador.nome == nome:
                            raise ValueError(Mensagens.ERRO_FICHEIRO_INVALIDO)
                    novos.append(Treinador(nome, vitorias))

                elif campos[0] == "P":
                    if len(novos) == 0:
                        raise ValueError(Mensagens.ERRO_FICHEIRO_INVALIDO)
                    pokemon = pokedex.gerar_pokemon(campos[1], int(campos[2]))
                    novos[-1].capturar_pokemon(pokemon)
                else:
                    raise ValueError(Mensagens.ERRO_FICHEIRO_INVALIDO)

        for treinador in novos:
            self.__treinadores.append(treinador)


# ===== T6 Estatísticas =====

    def top10(self):
        restantes = list(self.__treinadores)
        top = []
        while len(restantes) > 0 and len(top) < 10:
            melhor = restantes[0]
            for treinador in restantes:
                if treinador.vitorias > melhor.vitorias:
                    melhor = treinador
            top.append(melhor)
            restantes.remove(melhor)
        return tuple(top)

    def media_vitorias(self):
        if len(self.__treinadores) == 0:
            raise ValueError(Mensagens.ERRO_SEM_TREINADORES)
        soma = 0
        for treinador in self.__treinadores:
            soma += treinador.vitorias
        return soma / len(self.__treinadores)

    def equipa_mais_experiente(self):
        melhor = None
        for treinador in self.__treinadores:
            if len(treinador.equipa) > 0:
                if melhor is None or treinador.experiencia_equipa > melhor.experiencia_equipa:
                    melhor = treinador
        if melhor is None:
            raise ValueError(Mensagens.ERRO_EQUIPAS_VAZIAS)
        return melhor

    def pokemon_mais_comum(self):
        todos = []
        for treinador in self.__treinadores:
            for pokemon in treinador.equipa:
                todos.append(pokemon)
        if len(todos) == 0:
            raise ValueError(Mensagens.ERRO_EQUIPAS_VAZIAS)
        contagem = {}
        for pokemon in todos:
            if pokemon.nome in contagem:
                contagem[pokemon.nome] += 1
            else:
                contagem[pokemon.nome] = 1
        mais_comum = None
        for nome in contagem:
            if mais_comum is None or contagem[nome] > contagem[mais_comum]:
                mais_comum = nome
        return mais_comum

    def distribuicao_tipos(self):
        todos = []
        for treinador in self.__treinadores:
            for pokemon in treinador.equipa:
                todos.append(pokemon)
        if len(todos) == 0:
            raise ValueError(Mensagens.ERRO_EQUIPAS_VAZIAS)
        contagem = {}
        for pokemon in todos:
            for tipo in pokemon.tipos:
                if tipo in contagem:
                    contagem[tipo] += 1
                else:
                    contagem[tipo] = 1
        resultado = {}
        for tipo in contagem:
            resultado[tipo] = contagem[tipo] / len(todos)
        return resultado

# Escreva aqui os menus (T7-T10)
def menu_principal():
    pokedex = Pokedex("pokemon.txt")
    estadio = EstadioPokemon("Pokégramação")  
    opcao = None
    while opcao != 0:
        for i in range(len(OPCOES_PRINCIPAL)):
            print(f"{i + 1}. {OPCOES_PRINCIPAL[i]}")
        print("0. Sair")
        opcao = None

        while opcao is None:
            try:
                opcao = int(input(Mensagens.PEDIDO_OPCAO))
                if opcao < 0 or opcao > len(OPCOES_PRINCIPAL):
                    print(Mensagens.ERRO_OPCAO_INVALIDA)
                    opcao = None
            except ValueError:
                print(Mensagens.ERRO_OPCAO_INVALIDA)

        if opcao == 1:
            nome = input(Mensagens.PEDIDO_TREINADOR)
            try:
                treinador = estadio.obter_treinador(nome)
                menu_treinador(treinador, estadio, pokedex)
            except ValueError as e:
                print(e)
        elif opcao == 2:
            menu_gestao(estadio, pokedex)
        elif opcao == 3:
            menu_estatisticas(estadio)


def menu_gestao(estadio, pokedex):
    opcao = None
    while opcao != 0:
        for i in range(len(OPCOES_GESTAO)):
            print(f"{i + 1}. {OPCOES_GESTAO[i]}")
        print("0. Voltar")
        opcao = None
        while opcao is None:
            try:
                opcao = int(input(Mensagens.PEDIDO_OPCAO))
                if opcao < 0 or opcao > len(OPCOES_GESTAO):
                    print(Mensagens.ERRO_OPCAO_INVALIDA)
                    opcao = None
            except ValueError:
                print(Mensagens.ERRO_OPCAO_INVALIDA)
        if opcao == 1:
            filtro = input(Mensagens.PEDIDO_FILTRO)
            for treinador in estadio.treinadores:
                if filtro in treinador.nome:
                    print(treinador)
        elif opcao == 2:
            nome = input(Mensagens.PEDIDO_NOME)
            try:
                estadio.adicionar_treinador(nome)
            except ValueError as e:
                print(e)
        elif opcao == 3:
            ficheiro = input(Mensagens.PEDIDO_FICHEIRO)
            try:
                estadio.carregar_treinadores(ficheiro, pokedex)
            except:
                print(Mensagens.ERRO_FICHEIRO_INVALIDO)
        elif opcao == 4:
            ficheiro = input(Mensagens.PEDIDO_FICHEIRO)
            try:
                estadio.gravar_treinadores(ficheiro)
            except:
                print(Mensagens.ERRO_FICHEIRO_INVALIDO)


def menu_treinador(treinador, estadio, pokedex):
    opcao = None
    while opcao != 0:
        for i in range(len(OPCOES_TREINADOR)):
            print(f"{i + 1}. {OPCOES_TREINADOR[i]}")
        print("0. Voltar")
        opcao = None
        while opcao is None:
            try:
                opcao = int(input(Mensagens.PEDIDO_OPCAO))
                if opcao < 0 or opcao > len(OPCOES_TREINADOR):
                    print(Mensagens.ERRO_OPCAO_INVALIDA)
                    opcao = None
            except ValueError:
                print(Mensagens.ERRO_OPCAO_INVALIDA)
        if opcao == 1:
            if len(treinador.equipa) == 0:
                print(Mensagens.ERRO_EQUIPA_VAZIA)
            for pokemon in treinador.equipa:
                print(pokemon)
        elif opcao == 2:
            if len(treinador.equipa) >= MAX_EQUIPA:
                print(Mensagens.ERRO_EQUIPA_CHEIA)
            else:
                pokemon = pokedex.gerar_pokemon_aleatorio()
                treinador.capturar_pokemon(pokemon)
                print(Mensagens.CAPTURA_SUCESSO.format(pokemon=pokemon))
        elif opcao == 3:
            if len(treinador.equipa) == 0:
                print(Mensagens.ERRO_EQUIPA_VAZIA)
            else:
                for i in range(len(treinador.equipa)):
                    print(f"{i + 1}. {treinador.equipa[i]}")
                try:
                    posicao = int(input(Mensagens.PEDIDO_POSICAO))
                except ValueError:
                    posicao = 0
                try:
                    treinador.remover_da_equipa(posicao - 1)
                except ValueError as e:
                    print(e)
        elif opcao == 4:
            adversario = input(Mensagens.PEDIDO_TREINADOR)
            try:
                vencedor = estadio.batalhar(treinador.nome, adversario)
                if vencedor is None:
                    print(Mensagens.BATALHA_EMPATE)
                else:
                    print(Mensagens.BATALHA_VITORIA.format(vencedor=vencedor.nome))
            except ValueError as e:
                print(e)

def menu_estatisticas(estadio):
    opcao = None
    while opcao != 0:
        for i in range(len(OPCOES_ESTATISTICAS)):
            print(f"{i + 1}. {OPCOES_ESTATISTICAS[i]}")
        print("0. Voltar")
        opcao = None
        while opcao is None:
            try:
                opcao = int(input(Mensagens.PEDIDO_OPCAO))
                if opcao < 0 or opcao > len(OPCOES_ESTATISTICAS):
                    print(Mensagens.ERRO_OPCAO_INVALIDA)
                    opcao = None
            except ValueError:
                print(Mensagens.ERRO_OPCAO_INVALIDA)
        try:
            if opcao == 1:
                top = estadio.top10()
                if len(top) == 0:
                    print(Mensagens.ERRO_SEM_TREINADORES)
                for treinador in top:
                    print(treinador)
            elif opcao == 2:
                print(f"{estadio.media_vitorias():.2f}")
            elif opcao == 3:
                treinador = estadio.equipa_mais_experiente()
                print(treinador)
                for pokemon in treinador.equipa:
                    print(pokemon)
            elif opcao == 4:
                print(estadio.pokemon_mais_comum())
            elif opcao == 5:
                distribuicao = estadio.distribuicao_tipos()
                for tipo in distribuicao:
                    print(f"{tipo}: {distribuicao[tipo] * 100:.1f}%")
        except ValueError as e:
            print(e)

# ---------------------------------------------------------------------------
# NÃO ALTERAR O CÓDIGO A PARTIR DAQUI
# Este bloco inicia o programa quando o ficheiro é executado diretamente, mas
# não quando é importado (por exemplo, pelos testes automáticos).
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    menu_principal()


