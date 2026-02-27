url_arquivo = "lista_produtos.txt"

class Produto:

    def __init__(self, nome, valor, quantidade):
        self._nome = nome
        self._valor = valor
        self._quantidade = quantidade
        self.url = url_arquivo

    @property
    def nome(self):
        return self._nome

    @property
    def valor(self):
        return self._valor

    @property
    def quantidade(self):
        return self._quantidade

    @nome.setter
    def nome(self, nome):
        self._nome = nome

    @valor.setter
    def valor(self, valor):

        if valor < 0:
            raise  ValueError("O numero nao pode ser negativo")

        self._valor = valor

    @quantidade.setter
    def quantidade(self, quantidade):

        if quantidade < 0:
            raise  ValueError("O numero nao pode ser negativo")

        self._quantidade = quantidade

    def atualizar(self, nome, valor, quantidade):
        self.nome = nome
        self.valor = valor
        self.quantidade = quantidade

    def imprimir(self):
        print(f'{self._nome} - {self._valor}')

    @staticmethod
    def imprimir_arquivo(lista_produtos):

        nome_arquivo = "lista_produtos.txt"

        with open(nome_arquivo, "w", encoding="utf-8") as arquivo:

            for produto in lista_produtos:

                arquivo.write(
                    f"NOME: {produto.nome} \n"
                    f"VALOR: {produto.valor} \n"
                    f"QUANTIDADE: {produto.quantidade} \n"
                    f"TOTAL: {produto.valor * produto.quantidade} \n"
                    "-------------------------\n")


    @staticmethod
    def preencher_lista_txt():

        produtos : list[Produto] = []

        with open(url_arquivo, "r", encoding="utf-8") as arquivo:

            linhas = arquivo.readlines()
            linhas = [linha.strip() for linha in linhas]

            produto_atual = {}

            for linha in linhas:

                if linha.startswith("NOME:") :
                    produto_atual["nome"] = linha.split(":")[1].strip()

                elif linha.startswith("VALOR:") :
                    produto_atual["valor"] = linha.split(":")[1].strip()

                elif linha.startswith("QUANTIDADE:") :
                    produto_atual["quantidade"] = linha.split(":")[1].strip()

                elif linha.startswith("---") :

                    produto = Produto(
                        produto_atual["nome"],
                        float(produto_atual["valor"]),
                        int(produto_atual["quantidade"])
                    )

                    produtos.append(produto)

        return produtos





