CHAMADOS = {
    "1000": {
        "titulo": "Computador Não Liga",
        "status": "Aberto",
        "Tecnico": 'Joao'
    },
    "1001": {
        "titulo": "Impressora atolada",
        "status": 'Aberto',
        "tecnico": 'Joao' 
        }
}

for r in CHAMADOS:
    print(r)

for k, v in CHAMADOS.items():
    print(k, v)
    for key, valor in v.items():
        print(key, valor)