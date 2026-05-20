# SHALLOW COPY
# Cria uma nova estrutura externa.
#
# Apenas a lista principal é copiada.
# Objetos internos (listas, dicionários etc.)
# continuam compartilhados entre os objetos.
#
# Neste exemplo:
# - letters_copy adiciona um novo elemento
#   apenas na cópia.
#
# - letters_copy_fail modifica uma lista interna
#   compartilhada, afetando também o objeto original.


letters = ["a", "b", "c", [1, 2, 3]]

letters_copy = letters.copy()
letters_copy.append("d")

letters_copy_shared = letters.copy()
letters_copy_shared[3][0] = 40


print(f"Original: {letters}")
print(f"Shallow Copy: {letters_copy}")
print(f"Copy Fail: {letters_copy_shared}")