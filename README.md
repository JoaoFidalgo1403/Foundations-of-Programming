# Foundations of Programming

Projects for the **Foundations of Programming (FP)** course at Instituto Superior Técnico, 2021/2022.

Both projects are written in **Python** and focus on writing clean, well-documented functions and building programs from abstractions.

## Course Objectives

- Understand the fundamental concepts of programming: algorithms, procedural abstraction and data abstraction
- Treat programming as the construction of abstractions
- Get to know different programming paradigms
- Be able to develop programs in a high-level language (Python)

## Project 1: Buggy Data Base (BDB)

A user-authentication database has been corrupted and is wrongly locking out registered users. The project solves five independent tasks to recover it:

| Task | What it does | Main functions |
|---|---|---|
| 1. Fix the documentation | Removes "letter bursts" (adjacent pairs like `aA` that cancel out) and deletes anagrams of earlier words | `corrigir_palavra`, `eh_anagrama`, `corrigir_doc` |
| 2. Find the PIN | Follows movement instructions on a keypad to recover the database PIN | `obter_posicao`, `obter_digito`, `obter_pin` |
| 3. Check data consistency | Validates each entry's cipher against its checksum and keeps the corrupted ones | `eh_entrada`, `validar_cifra`, `filtrar_bdb` |
| 4. Decrypt the content | Computes a security number and uses it to decrypt each entry | `obter_num_seguranca`, `decifrar_texto`, `decifrar_bdb` |
| 5. Debug passwords | Checks passwords against general and per-user rules | `eh_utilizador`, `eh_senha_valida`, `filtrar_senhas` |

```python
>>> corrigir_palavra('cCdatabasacCADde')
'database'
```

**What it practises:** string and tuple processing, recursion and iteration, argument validation with `ValueError`, and breaking problems into small helper functions.

## Project 2: The Meadow

A simulation of a meadow ecosystem where predators and prey move, eat, reproduce and die over successive generations.

The program is built on three **abstract data types**, each with constructors, selectors, modifiers, recognisers, tests and a string conversion:

- **`posicao`**: a position on the grid, with its adjacent positions in clockwise order
- **`animal`**: a predator or prey, with age, hunger and reproduction and feeding frequencies
- **`prado`**: the meadow itself, with mountains on the edges, rocks, and the animals on it

On top of these, `geracao` runs one generation and `simula_ecossistemas` runs a full simulation from a configuration file.

**Example:** mice (`m`) and a lynx (`L`) on a meadow with two rocks (`@`), simulated for 200 generations:

```
config.txt
(11, 4)
((4, 2), (5, 2))
('mouse', 2, 0, (2, 2))
('mouse', 2, 0, (4, 3))
('mouse', 2, 0, (10, 2))
('lynx', 10, 3, (3, 2))
```

```python
>>> simula_ecossistemas('config.txt', 200, False)
Predadores: 0 vs Presas: 28 (Gen. 200)
+----------+
|mmmmmmmmmm|
|mmm@@mmmmm|
|mmmmmmmmmm|
+----------+
(0, 28)
```

The lynx starves, and the mice fill the meadow.

**What it practises:** designing and respecting abstraction barriers, so the simulation logic never touches the internal representation of the data types.

## Running

Each project is a single Python file. Import it and call its functions:

```bash
cd "Project 2"
python3 -c "from Projeto2 import *; simula_ecossistemas('config.txt', 200, True)"
```

## Repository Structure

```
Project 1/
├── Projeto1.py                 # Buggy Data Base
├── FP2122P1_publictests.py     # Public test cases from the course
└── Enunciado.pdf               # Project statement (Portuguese)
Project 2/
├── Projeto2.py                 # The Meadow simulation
└── Enunciado.pdf               # Project statement (Portuguese)
```
