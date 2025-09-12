import json

CHAMADOS = {}

#Lógica para gerar ID's dinamicas e sequenciais
def pegarUltimoID():
    ultimoElemento = 0
    if CHAMADOS:
        for id in CHAMADOS:
            ultimoElemento = int(id)
        return ultimoElemento + 1
    else:
        return 1000

try:
    with open('baseDeDados.json', 'r', encoding='utf-8') as arquivo:
        CHAMADOS = json.load(arquivo)
except FileNotFoundError:
    CHAMADOS = {}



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

    solicitante = str(input('Seu nome: ')).strip()
    descricao = str(input('Descrição detalhada: ')).strip()

    #Status Inicial
    chamadoAtual = {}
    chamadoAtual["solicitante"] = solicitante
    chamadoAtual['descricao'] = descricao
    chamadoAtual['status'] = "Aberto"

    #ID do chamado
    id = pegarUltimoID()
    CHAMADOS[id] = chamadoAtual
    salvarDados()
    print(f"Chamado #{id} Criado com sucesso! ")
    

