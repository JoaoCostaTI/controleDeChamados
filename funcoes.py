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