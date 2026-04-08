# Nome dos integrantes: Esther Vitória e Anne Julie

class Livro:
    def __init__(self, titulo, qtdPaginas, paginasLidas):
        self.titulo = titulo
        self.qtdPaginas = qtdPaginas
        self.paginasLidas = paginasLidas

    def getTitulo(self):
        return self.titulo

    def setTitulo(self, titulo):
        self.titulo = titulo

    def getQtdPaginas(self):
        return self.qtdPaginas

    def setQtdPaginas(self, qtdPaginas):
        self.qtdPaginas = qtdPaginas

    def getPaginasLidas(self):
        return self.paginasLidas

    def setPaginasLidas(self, paginasLidas):
        self.paginasLidas = paginasLidas

    def verificarProgresso(self):
        if self.qtdPaginas > 0:
            porcentagem = (self.paginasLidas / self.qtdPaginas) * 100
            print(f"Você já leu {porcentagem:.2f}% do livro")
        else:
            print("Quantidade de páginas inválida.")


def main():
    titulo = input("Digite o título do livro: ")
    qtdPaginas = int(input("Digite a quantidade de páginas: "))
    paginasLidas = int(input("Digite a quantidade de páginas lidas: "))

    livro = Livro(titulo, qtdPaginas, paginasLidas)

    novaQtd = int(input("Digite a NOVA quantidade de páginas: "))
    livro.setQtdPaginas(novaQtd)

    print(f"O livro {livro.getTitulo()} possui {livro.getQtdPaginas()} páginas")

    novasPaginasLidas = int(input("Digite a NOVA quantidade de páginas lidas: "))
    livro.setPaginasLidas(novasPaginasLidas)

    livro.verificarProgresso()


if __name__ == "__main__":
    main()