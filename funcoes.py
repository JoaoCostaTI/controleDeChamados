import json

CHAMADOS = {}
ULTIMO_ID_VALIDO = 1000

#Lógica para gerar ID's dinamicas e sequenciais
def encontrarUltimoID():
    global ULTIMO_ID_VALIDO 
    if CHAMADOS:
        return max(CHAMADOS.keys())
    else:
        return print("Cadastre ao menos 1 chamado! ")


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
    cabecalho("ABERTURA NOVO CHAMADO")

    solicitante = str(input('Seu nome: '))
    ativoAssociado = str(input('Equipamento com defeito: '))
    titulo = str(input('Titulo do chamado: '))
    descricao = str(input('Descrição detalhada: '))

    #ID do chamado
    encontrarUltimoID()
    print(f"Chamado #{ULTIMO_ID_VALIDO}")

    #Status Inicial

    CHAMADOS[ULTIMO_ID_VALIDO] = ULTIMO_ID_VALIDO[solicitante]
    CHAMADOS[ULTIMO_ID_VALIDO] = ULTIMO_ID_VALIDO[ativoAssociado]
    CHAMADOS[ULTIMO_ID_VALIDO] = ULTIMO_ID_VALIDO[titulo]
    CHAMADOS[ULTIMO_ID_VALIDO] = ULTIMO_ID_VALIDO[descricao]
    

