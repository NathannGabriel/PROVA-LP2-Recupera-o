livros = []

with open("livros_avaliacao.txt", "r", encoding="utf-8") as arq:
    for linha in arq:
        ano, titulo, autor, nota, status = linha.strip().split(", ", 4)
        nota = float(nota)

        if status in ["lido", "lendo"]:
            livros.append((ano, titulo, autor, nota, status))

livros_ordenados = sorted(livros, key=lambda x: x[3], reverse=True)

top5 = livros_ordenados[:5]

with open("livros_recomendados.txt", "w", encoding="utf-8") as saida:
    for l in top5:
        saida.write(f"{l[0]}, {l[1]}, {l[2]}, {l[3]}, {l[4]}\n")

print("Arquivo 'livros_recomendados.txt' criado com sucesso!")
