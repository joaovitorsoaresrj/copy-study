# DEEP COPY
# Cria uma cópia totalmente independente do objeto original.
#
# O módulo copy.deepcopy() duplica:
# - o dicionário externo
# - listas internas
# - dicionários internos
# - outros objetos aninhados
#
# Alterações feitas em letters_copy não afetam
# o dicionário original.

import copy

letters = {
    "nome": "João Vitor",
    "idade": 27,
    "cidade": "São Paulo",
    "cursos": ["Python", "Java", "JavaScript"]
}

letters_copy = copy.deepcopy(letters)
letters_copy["cursos"].append("C++")
letters_copy["cidade"] = "Rio de Janeiro"


# print(f"Original: {letters}", sep = "\n")
# print(f"Deep Copy: {letters_copy}", sep = "\n")

print("Original:")
for chave, valor in letters.items():
    print(chave, valor)


print("")

print("Deep Copy:")
for chave, valor in letters_copy.items():
    print(chave, valor)
