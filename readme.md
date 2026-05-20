# Python - Reference, Shallow Copy and Deep Copy

Projeto simples desenvolvido para estudar as diferenças entre **Reference**, **Shallow Copy** e **Deep Copy** em Python utilizando exemplos práticos.

## Estrutura do projeto

```text
copy-study/
│
├── reference.py
├── shallow_copy.py
├── deep_copy.py
└── README.md
```

## 1. Reference

Uma referência não cria uma nova cópia do objeto.

Quando fazemos:

```python
letters_copy = letters
```

as duas variáveis apontam para o mesmo endereço de memória.

Exemplo:

```python
letters = ["a", "b", "c"]

letters_copy = letters
letters_copy.append("d")
```

Saída:

```text
Original: ['a', 'b', 'c', 'd']
Reference: ['a', 'b', 'c', 'd']
```

Qualquer alteração feita em uma variável modifica o mesmo objeto.

---

## 2. Shallow Copy

Uma shallow copy cria uma nova estrutura externa, mas objetos internos continuam compartilhados.

Exemplo:

```python
letters = ["a", "b", "c", [1, 2, 3]]

letters_copy = letters.copy()
letters_copy.append("d")

letters_copy_fail = letters.copy()
letters_copy_fail[3][0] = 40
```

Saída:

```text
Original: ['a', 'b', 'c', [40, 2, 3]]

Shallow Copy: ['a', 'b', 'c', [40, 2, 3], 'd']

Copy Fail: ['a', 'b', 'c', [40, 2, 3]]
```

Neste exemplo:

**letters_copy**

```python
letters_copy.append("d")
```

Modifica apenas a cópia porque o elemento foi adicionado na estrutura externa.

**letters_copy_fail**

```python
letters_copy_fail[3][0] = 40
```

Modifica a lista interna compartilhada, afetando também o objeto original.

---

## 3. Deep Copy

Uma deep copy cria uma cópia totalmente independente.

Exemplo:

```python
import copy

letters_copy = copy.deepcopy(letters)
```

Objetos internos também são duplicados.

Saída:

```text
Original:
nome João Vitor
idade 27
cidade São Paulo
cursos ['Python', 'Java', 'JavaScript']

Deep Copy:
nome João Vitor
idade 27
cidade Rio de Janeiro
cursos ['Python', 'Java', 'JavaScript', 'C++']
```

Mesmo alterando listas internas ou outros objetos aninhados, o original permanece inalterado.

---

## Resumo

| Tipo | Nova estrutura externa | Copia objetos internos |
|-------|-------------------------|-------------------------|
| Reference | ❌ | ❌ |
| Shallow Copy | ✅ | ❌ |
| Deep Copy | ✅ | ✅ |

## Quando usar cada um?

- Reference (`=`): quando você quer trabalhar com o mesmo objeto.
- Shallow Copy (`copy()`): quando precisa copiar apenas a estrutura principal.
- Deep Copy (`copy.deepcopy()`): quando precisa de uma cópia totalmente independente.

## Tecnologias

- Python 3