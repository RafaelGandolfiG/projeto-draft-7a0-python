import random

selecoes = [
    {
        "ano": 1982,
        "pais": "Itália",
        "jogadores": {
            "gol": "Zoff",
            "rb": "Gentile",
            "zag1": "Scirea",
            "zag2": "Collovati",
            "lb": "Cabrini",
            "vol": "Oriali",
            "cm1": "Tardelli",
            "cm2": "Antognoni",
            "rw": "Conti",
            "st": "Rossi",
            "lw": "Graziani"
        }
    },
    {
        "ano": 1986,
        "pais": "Argentina",
        "jogadores": {
            "gol": "Pumpido",
            "rb": "Brown",
            "zag1": "Ruggeri",
            "zag2": "Cuciuffo",
            "lb": "Olarticoechea",
            "vol": "Batista",
            "cm1": "Giusti",
            "cm2": "Enrique",
            "rw": "Burruchaga",
            "st": "Valdano",
            "lw": "Maradona"
        }
    },
    {
        "ano": 1990,
        "pais": "Alemanha",
        "jogadores": {
            "gol": "Illgner",
            "rb": "Berthold",
            "zag1": "Kohler",
            "zag2": "Augenthaler",
            "lb": "Brehme",
            "vol": "Buchwald",
            "cm1": "Matthäus",
            "cm2": "Hassler",
            "rw": "Littbarski",
            "st": "Klinsmann",
            "lw": "Völler"
        }
    },
    {
        "ano": 1994,
        "pais": "Brasil",
        "jogadores": {
            "gol": "Taffarel",
            "rb": "Jorginho",
            "zag1": "Aldair",
            "zag2": "Márcio Santos",
            "lb": "Branco",
            "vol": "Dunga",
            "cm1": "Mauro Silva",
            "cm2": "Mazinho",
            "rw": "Zinho",
            "st": "Romário",
            "lw": "Bebeto"
        }
    },
    {
        "ano": 1998,
        "pais": "França",
        "jogadores": {
            "gol": "Barthez",
            "rb": "Thuram",
            "zag1": "Blanc",
            "zag2": "Desailly",
            "lb": "Lizarazu",
            "vol": "Deschamps",
            "cm1": "Petit",
            "cm2": "Djorkaeff",
            "rw": "Zidane",
            "st": "Guivarc'h",
            "lw": "Henry"
        }
    },
    {
        "ano": 2002,
        "pais": "Brasil",
        "jogadores": {
            "gol": "Marcos",
            "rb": "Cafu",
            "zag1": "Lúcio",
            "zag2": "Roque Júnior",
            "lb": "Roberto Carlos",
            "vol": "Gilberto Silva",
            "cm1": "Kléberson",
            "cm2": "Rivaldo",
            "rw": "Juninho Paulista",
            "st": "Ronaldo",
            "lw": "Ronaldinho"
        }
    },
    {
        "ano": 2006,
        "pais": "Itália",
        "jogadores": {
            "gol": "Buffon",
            "rb": "Zambrotta",
            "zag1": "Cannavaro",
            "zag2": "Materazzi",
            "lb": "Grosso",
            "vol": "Gattuso",
            "cm1": "Pirlo",
            "cm2": "Perrotta",
            "rw": "Camoranesi",
            "st": "Toni",
            "lw": "Totti"
        }
    },
    {
        "ano": 2010,
        "pais": "Espanha",
        "jogadores": {
            "gol": "Casillas",
            "rb": "Ramos",
            "zag1": "Piqué",
            "zag2": "Puyol",
            "lb": "Capdevila",
            "vol": "Busquets",
            "cm1": "Xabi Alonso",
            "cm2": "Xavi",
            "rw": "Iniesta",
            "st": "Villa",
            "lw": "Pedro"
        }
    },
    {
        "ano": 2014,
        "pais": "Alemanha",
        "jogadores": {
            "gol": "Neuer",
            "rb": "Lahm",
            "zag1": "Boateng",
            "zag2": "Hummels",
            "lb": "Höwedes",
            "vol": "Schweinsteiger",
            "cm1": "Khedira",
            "cm2": "Kroos",
            "rw": "Özil",
            "st": "Klose",
            "lw": "Müller"
        }
    },
    {
        "ano": 2018,
        "pais": "França",
        "jogadores": {
            "gol": "Lloris",
            "rb": "Pavard",
            "zag1": "Varane",
            "zag2": "Umtiti",
            "lb": "Hernández",
            "vol": "Kanté",
            "cm1": "Pogba",
            "cm2": "Matuidi",
            "rw": "Mbappé",
            "st": "Giroud",
            "lw": "Griezmann"
        }
    },
    {
        "ano": 2022,
        "pais": "Argentina",
        "jogadores": {
            "gol": "Martínez",
            "rb": "Molina",
            "zag1": "Romero",
            "zag2": "Otamendi",
            "lb": "Tagliafico",
            "vol": "De Paul",
            "cm1": "Enzo Fernández",
            "cm2": "Mac Allister",
            "rw": "Messi",
            "st": "Julián Álvarez",
            "lw": "Di María"
        }
    }
]

dicionario = {
    'gol': '',
    'zag1': '',
    'zag2': '',
    'lb': '',
    'rb': '',
    'vol': '',
    'cm1': '',
    'cm2': '',
    'lw': '',
    'rw': '',
    'st': ''
}

print('==========7 a 0==========')

pulos = 3

while True:
    selecao = random.choice(selecoes)

    print(selecao['pais'], selecao['ano'])

    pular = input('pular? ').lower()

    if pular == 's':
        if pulos > 0:
            pulos -= 1
            print(f'Pulos restantes: {pulos}')
            continue
        else:
            print('Você não tem mais pulos!')

    posicao = input('Digite a posição: ').lower()

    if posicao not in dicionario:
        print('nao tem essa posicao')
        continue

    if dicionario[posicao] != '':
        print('Essa posição já está preenchida')
        continue

    print('Jogadores disponíveis:')

    for jogador in selecao['jogadores'].values():
        print(jogador)

    jogador = input('qual jogador da selecao quer adicionar? ')

    if jogador not in selecao['jogadores'].values():
        print('Esse jogador não existe nessa seleção')
        continue

    if jogador != selecao['jogadores'][posicao]:
        print('Esse jogador não joga nessa posição')
        continue

    dicionario[posicao] = jogador

    print()

    for pos, jog in dicionario.items():
        print(pos, jog)

    terminou = input('terminou? ').lower()

    if terminou == 's':
        break