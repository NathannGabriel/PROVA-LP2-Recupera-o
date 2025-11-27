with open("livros.txt", "r", encoding="utf-8") as arquivo:
    linhas = arquivo.readlines()

with open("livros_avaliacao.txt", "w", encoding="utf-8") as saida:
    for linha in linhas:
        ano, titulo, autor = linha.strip().split(", ", 2)

        while True:
            try:
                nota = float(input(f"Digite a nota (0 a 10) para '{titulo}': "))
                if 0 <= nota <= 10:
                    break
                else:
                    print("A nota deve estar entre 0 e 10.")
            except:
                print("Digite um número válido.")

        while True:
            status = input(f"Status de leitura ('lido', 'lendo', 'na fila') para '{titulo}': ").lower()
            if status in ["lido", "lendo", "na fila"]:
                break
            else:
                print("Status inválido. Tente novamente.")

        saida.write(f"{ano}, {titulo}, {autor}, {nota}, {status}\n")

print("Arquivo 'livros_avaliacao.txt' criado com sucesso!")
