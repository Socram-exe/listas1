from unicodedata import name


usuarios = [
    ["alice","alice@gmail.com",30],
    ["fudencio","fudencio@gmail.com",58],
    ["chupson ","chupson@gmail.com",35],
    ["perry   ","ornitorrinco@gmail.com",24],
    ["xereca  ","xereca@gmail.com",18]
]
for usuario in range(len(usuarios)):
    nome = usuarios[usuario][0]
    email = usuarios[usuario][1]
    idade = usuarios[usuario][2]
    print(f"Nome: {nome} | Email: {email} | Idade: {idade}")

    print("-------------------------------------------------------------")
    print(" "*61)
#######################################################################
print("Usuario 1")

print("-"*61)

print(f"Nome: {usuarios[0][0]} | Email: {usuarios[0][1]} | Idade: {usuarios[0][2]}")
emails = [usuario[1] for usuario in usuarios]
idades = [usuario[2] for usuario in usuarios]

print(" "*61)

print("Usuario 2")

print("-"*61)

print(f"Nome: {usuarios[1][0]} | Email: {usuarios[1][1]} | Idade: {usuarios[1][2]}")
emails = [usuario[1] for usuario in usuarios]
idades = [usuario[2] for usuario in usuarios]


