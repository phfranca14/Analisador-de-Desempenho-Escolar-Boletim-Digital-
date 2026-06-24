import os
opcao = 0
alunos, notas, boletins = [], [], []

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def pressione_enter():
    input('\nPressione ENTER para continuar...')

def show_title():
    print('\n==============================================')
    print('     BOLETIM DIGITAL - DESEMPENHO ESCOLAR')
    print('==============================================\n')

def show_menu(menu, opcoes=True):
    global opcao
    linha = '+------------------------------+'
    clear_screen()
    show_title()
    menus = {
        'principal': ['| 1. Aluno                     |', '| 2. Nota                      |', '| 3. Boletim                   |', '| 0. Sair                      |'],
        'aluno': ['| ALUNO                        |', linha, '| 1. Novo Aluno                |', '| 2. Listar Alunos             |', '| 3. Excluir Aluno             |', '| 0. Voltar                    |'],
        'nota': ['| NOTA                         |', linha, '| 1. Nova Nota                 |', '| 2. Listar Notas              |', '| 3. Excluir Nota              |', '| 0. Voltar                    |'],
        'boletim': ['| BOLETIM                      |', linha, '| 1. Novo Boletim              |', '| 2. Listar Boletim            |', '| 3. Media da Sala             |', '| 4. Excluir Boletim           |', '| 0. Voltar                    |'],
        'novo_aluno': ['| NOVO ALUNO                   |'], 'listar_alunos': ['| LISTAR ALUNOS                |'], 'excluir_aluno': ['| EXCLUIR ALUNO                |'],
        'nova_nota': ['| NOVA NOTA                    |'], 'listar_notas': ['| LISTAR NOTAS                 |'], 'excluir_nota': ['| EXCLUIR NOTA                 |'],
        'novo_boletim': ['| NOVO BOLETIM                 |'], 'listar_boletim': ['| LISTAR BOLETIM               |'], 'media_sala': ['| MEDIA DA SALA                |'], 'excluir_boletim': ['| EXCLUIR BOLETIM              |']
    }
    print(linha)
    for item in menus.get(menu, []):
        print(item)
    print(linha)
    if opcoes:
        opcao = input('Escolha a opcao desejada: ')

def buscar_aluno(username):
    for a in alunos:
        if a[0].lower() == username.lower():
            return a
    return None

def buscar_boletim(numero):
    for b in boletins:
        if b[0] == numero:
            return b
    return None

def cadastrar_aluno():
    username = input('\nUsername (unico): ').strip()
    if not username:
        print('[!] Username vazio.')
    elif buscar_aluno(username):
        print('[!] Username ja existe.')
    else:
        nome = input('Nome: ').strip()
        email = input('Email: ').strip()
        alunos.append([username, nome, email])
        print('[OK] Aluno cadastrado!')
    pressione_enter()

def listar_alunos():
    print()
    if not alunos:
        print('Nenhum aluno cadastrado.')
    else:
        for a in alunos:
            print(f'Username: {a[0]} | Nome: {a[1]} | Email: {a[2]}')
    pressione_enter()

def excluir_aluno():
    global boletins
    username = input('\nUsername do aluno: ').strip()
    aluno = buscar_aluno(username)
    if not aluno:
        print('[!] Aluno nao encontrado.')
    else:
        alunos.remove(aluno)
        boletins = [b for b in boletins if b[1].lower() != username.lower()]
        print('[OK] Aluno removido!')
    pressione_enter()

def cadastrar_nota():
    try:
        valor = float(input('\nDigite a nota: '))
        if valor < 0 or valor > 10:
            print('[!] Nota inválida. Digite um valor entre 0 e 10')
        else:
            notas.append(valor)
            print('[OK] Nota cadastrada!')
    except ValueError:
        print('[!] Valor invalido.')
    pressione_enter()

def listar_notas():
    print()
    if not notas:
        print('Nenhuma nota cadastrada.')
    else:
        for i, nota in enumerate(notas, 1):
            print(f'Nota {i}: {nota}')
    pressione_enter()

def excluir_nota():
    try:
        numero = int(input('\nNumero da nota: '))
        if 1 <= numero <= len(notas):
            notas.pop(numero - 1)
            print('[OK] Nota removida!')
        else:
            print('[!] Nota nao encontrada.')
    except ValueError:
        print('[!] Numero invalido.')
    pressione_enter()

def cadastrar_boletim():
    if not alunos:
        print('\n[!] Cadastre um aluno primeiro.')
        pressione_enter()
        return
    if not notas:
        print('\n[!] Cadastre uma nota primeiro.')
        pressione_enter()
        return
    numero = len(boletins) + 1
    username = input('\nUsername do aluno: ').strip()
    aluno = buscar_aluno(username)
    if not aluno:
        print('[!] Aluno nao encontrado.')
    elif [b for b in boletins if b[1].lower() == username.lower()]:
        print('[!] Esse aluno ja possui boletim.')
    else:
        print('\nNotas disponiveis:')
        for i, nota in enumerate(notas, 1):
            print(f'{i}. {nota}')
        try:
            qtd = int(input('Quantas notas deseja adicionar ao boletim? '))
            lista_notas = []
            for _ in range(qtd):
                pos = int(input('Numero da nota: '))
                if 1 <= pos <= len(notas):
                    lista_notas.append(notas[pos - 1])
                else:
                    print('[!] Numero invalido.')
                    pressione_enter()
                    return
            boletins.append([numero, username, lista_notas])
            print(f'[OK] Boletim #{numero} criado!')
        except ValueError:
            print('[!] Valor invalido.')
    pressione_enter()

def listar_boletim():
    username = input('\nUsername do aluno: ').strip()
    aluno = buscar_aluno(username)
    boletim = next((b for b in boletins if b[1].lower() == username.lower()), None)
    if not aluno:
        print('[!] Aluno nao encontrado.')
    elif not boletim:
        print('[!] Boletim nao encontrado.')
    else:
        print(f'\nBoletim #{boletim[0]} - {aluno[1]}')
        soma = 0
        for i, nota in enumerate(boletim[2], 1):
            print(f'Nota {i}: {nota}')
            soma += nota
        print(f'Media geral: {soma / len(boletim[2]):.2f}')
    pressione_enter()

def calcular_media_sala():
    print()
    if not boletins:
        print('Nenhum boletim cadastrado.')
        pressione_enter()
        return
    todas = []
    for b in boletins:
        todas += b[2]
    print(f'Media geral da sala: {sum(todas) / len(todas):.2f}\n')
    ranking = []
    for b in boletins:
        aluno = buscar_aluno(b[1])
        media = sum(b[2]) / len(b[2])
        ranking.append([aluno[0], aluno[1], media])
    ranking.sort(key=lambda x: x[2], reverse=True)
    print('Ranking dos alunos:')
    for i, r in enumerate(ranking, 1):
        print(f'{i}º - {r[1]} ({r[0]}) -> {r[2]:.2f}')
    pressione_enter()

def excluir_boletim():
    global boletins
    try:
        numero = int(input('\nNumero do boletim: '))
        antes = len(boletins)
        boletins = [b for b in boletins if b[0] != numero]
        print('[OK] Boletim removido!' if len(boletins) < antes else '[!] Boletim nao encontrado.')
    except ValueError:
        print('[!] Numero invalido.')
    pressione_enter()

while True:
    show_menu('principal')
    if opcao == '1':
        show_menu('aluno')
        if opcao == '1':
            show_menu('novo_aluno', False)
            cadastrar_aluno()
        elif opcao == '2':
            show_menu('listar_alunos', False)
            listar_alunos()
        elif opcao == '3':
            show_menu('excluir_aluno', False)
            excluir_aluno()
    elif opcao == '2':
        show_menu('nota')
        if opcao == '1':
            show_menu('nova_nota', False)
            cadastrar_nota()
        elif opcao == '2':
            show_menu('listar_notas', False)
            listar_notas()
        elif opcao == '3':
            show_menu('excluir_nota', False)
            excluir_nota()
    elif opcao == '3':
        show_menu('boletim')
        if opcao == '1':
            show_menu('novo_boletim', False)
            cadastrar_boletim()
        elif opcao == '2':
            show_menu('listar_boletim', False)
            listar_boletim()
        elif opcao == '3':
            show_menu('media_sala', False)
            calcular_media_sala()
        elif opcao == '4':
            show_menu('excluir_boletim', False)
            excluir_boletim()
    elif opcao == '0':
        break
    else:
        print('Opcao invalida!')
        pressione_enter()

clear_screen()
print('Programa encerrado.')
