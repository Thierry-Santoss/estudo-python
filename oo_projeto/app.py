from modelos.biblioteca import Biblioteca
from modelos.itens.livro import Livro
from modelos.itens.revista import Revista

livro1 = Livro("1984", "George Orwell", 30.0, "084-3245")
livro2 = Livro("Brave New World", "Aldous Huxley", 25.0, "084-324565987")
revista1 = Revista("National Geographic", "John Doe", 15.0, "Quinta")

livro1.aplicar_desconto()
revista1.aplicar_desconto()

biblioteca_cidade = Biblioteca("Biblioteca da Cidade")
# biblioteca_cidade.alterna_estado()
# biblioteca_cidade.receber_avaliacao("Fulano", 8.5)
biblioteca_cidade.adicionar_item(livro1)
biblioteca_cidade.adicionar_item(revista1)
biblioteca_cidade.adicionar_item(livro2)

biblioteca_shopping = Biblioteca("Biblioteca do Shoping")
# biblioteca_shopping.alterna_estado()
# biblioteca_shopping.receber_avaliacao("Sicrano", 9.5)
# biblioteca_shopping.receber_avaliacao("Sicrano", 6.5)


def main():
    # Biblioteca.listar_bibliotecas()
    print(vars(livro1))
    print(vars(revista1))
    biblioteca_cidade.exibir_itens()


if __name__ == "__main__":
    main()
