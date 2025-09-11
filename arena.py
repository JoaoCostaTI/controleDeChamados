CHAMADOS = {
    1000 : {
        "titulo": "Computador Não Liga",
        "status": "Aberto",
        "Tecnico": 'Joao'
    },
    1001 : {
        "titulo": "Impressora atolada",
        "status": 'Aberto',
        "tecnico": 'Joao' 
        }
}



ultimoID = max(CHAMADOS)
CHAMADOS[ultimoID+1] = CHAMADOS['titulo'] = "Computador"


print(CHAMADOS)

for r in CHAMADOS:
    print(r)

print(ultimoID)
