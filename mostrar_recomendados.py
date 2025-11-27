livros = []

with open("livros_recomendados.txt", "r", encoding="utf-8") as arq:
    for linha in arq:
        ano, titulo, autor, nota, status = linha.strip().split(", ", 4)
        nota = float(nota)
        livros.append((ano, titulo, autor, nota, status))

livros.sort(key=lambda x: x[3], reverse=True)

for livro in livros:
    print(f"{livro[1]} - Nota: {livro[3]}")
