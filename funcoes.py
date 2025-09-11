import json

CHAMADOS = {}

try:
    with open('baseDeDados.json', 'r', encoding='utf-8') as arquivo:
        CHAMADOS = json.load(arquivo)
except FileNotFoundError:
    CHAMADOS = {}

def encontrarUltimoID():
    for id in CHAMADOS["id"]

def salvarDados():
    with open('baseDeDados.json', 'w', encoding='utf-8') as arquivo:
        json.dump(CHAMADOS, arquivo, ensure_ascii=False, indent=4)

def cabecalho(msg=""):
    tam = 60
    print('=' * tam)
    print(f"{msg.center(tam)}")
    print('=' * tam)

def resumo(user="",chamadoAberto = 0, chamadoAndamento = 0):
    print(f'Olá, {user}!\n')
    print('Resumo rápido:')
    print(f"  - Você tem {chamadoAberto} chamados ABERTOS.")
    print(f"  - Você tem {chamadoAndamento} chamados em ANDAMENTO atribuídos a você.")

def menu():
    print("[1] Ver lista de Chamados\n[2] Criar novo Chamado\n[3] Buscar por um chamado Específico\n[0] Sair do Sistema\n")

def abrirChamado():
    solicitante = str(input('Solicitante: '))
    ativoAssociado = str(input('Equipamento com defeito: '))
    titulo = str(input('Titulo do chamado: '))
    descricao = str(input('Descrição detalhada: '))

    #ID do chamado
    #Status Inicial


