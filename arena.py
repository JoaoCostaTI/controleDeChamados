with open('geradorID.txt', 'w') as arquivo:
    for id in range(1000, 1000000000):
        arquivo.write(str(id) + "\n")
    
with open('geradorID.txt', 'r') as arquivo:
    for id in arquivo:
        print(type(id))