# REFERENCE
# Não cria uma nova cópia do objeto.
#
# A variável letters_copy apenas recebe
# a referência do mesmo objeto em memória.
#
# Alterações feitas em qualquer variável
# afetam o mesmo objeto compartilhado.


letters = ["a", "b", "c"]

letters_copy = letters
letters_copy.append("d")

print(f"Original: {letters}")
print(f"Reference: {letters_copy}")