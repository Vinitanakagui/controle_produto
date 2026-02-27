from Aula2 import produto
from Aula2.produto import Produto

def iniciar_produto():
    return Produto.preencher_lista_txt()

def inserir_produto(produtos):

    nome = input("Digite o nome do produto: ").upper()
    valor = float(input("Digite o valor do produto: "))
    quantidade = int(input("Digite o quantidade do produto: "))

    produto = Produto(nome, valor, quantidade)
    produtos.append(produto)

def consultar_produtos(produtos):

    nome = input("Digite o nome do produto: ").upper()

    resultado = [produto for produto in produtos if nome in produto.nome]

    for x in resultado:
        print(f"Nome: {x.nome}")
        print(f"Valor: {x.valor}")
        print(f"Quantidade: {x.quantidade}")
        print(f"Total: {x.valor * x.quantidade}")
        print("-------------------------")

def salvar_txt(produtos):

    if len(produtos) == 0:
        print("Lista de produtos vazia")
        return

    Produto.imprimir_arquivo(produtos)

def imprimir_console(produtos):

    for produto in produtos:
        print(f"NOME: {produto.nome}")
        print(f"VALOR: {produto.valor}")
        print(f"QUANTIDADE: {produto.quantidade}")
        print(f"TOTAL: {produto.valor * produto.quantidade}")
        print("-------------------------\n")


def salvar(produtos):

    print("[0] - Sair")
    print("[1] - Salvar TXT")

    opcao = int(input("Escolha uma opcao: "))

    if opcao == 1:
        salvar_txt(produtos)

def menu_edit(produtos_edit):

    print("Escolha um produto:")
    print("[0] - Sair")

    for i in range(len(produtos_edit)):
        print(f"[{i + 1}] - {produtos_edit[i].nome}")

    opcao = int(input("Qual produto gostaria de editar?: "))

    if opcao == 0:
        return None

    if 1 <= opcao <= len(produtos_edit):
        return produtos_edit[opcao - 1]

    print("Opcao invalida.")
    return None

def editar_produto(produtos):

    while True:

        nome = input("Digite o nome do produto (-1 para sair): ").upper()

        if nome == "-1":
            return

        produtos_edit = [
            produto for produto in produtos
            if nome in produto.nome
        ]

        if len(produtos_edit) == 0:
            print("Produto não encontrado. Tente novamente.")
        else:
            break

    produto_edit = menu_edit(produtos_edit)

    if produto_edit:

        print("Produto a ser editado: ")
        print("NOME: ", produto_edit.nome)
        print("VALOR: ", produto_edit.valor)
        print("QUANTIDADE: ", produto_edit.quantidade)
        print("\n")

        nome = input("Digite o novo nome do produto: ").upper()
        valor = float(input("Digite o novo valor do produto: "))
        quantidade = int(input("Digite a nova quantidade do produto: "))

        produto_edit.atualizar(nome, valor, quantidade)

        print("Produto atualizado com sucesso!")


def menu(produtos):

    opcao = -1

    while opcao != 0:

        print("[0] - Sair")
        print("[1] - Inserir")
        print("[2] - Consultar")
        print("[3] - Editar Produto")
        print("[4] - Imprimir Console")
        print("[5] - Salvar TXT")


        opcao = int(input("Escolha uma opcao: "))

        match opcao:
            case 1:
                inserir_produto(produtos)
            case 2:
                consultar_produtos(produtos)
            case 3:
                editar_produto(produtos)
            case 4:
                imprimir_console(produtos)
            case 5:
                salvar_txt(produtos)
            case _:

               if opcao == 0:
                   print("Deseja sair sem salvar as mudanças?")
                   salvar(produtos)
                   print("Saindo do sistema...")

               else:
                  print("Opcao invalida. Tente novamente")


if __name__ == "__main__":

    produtos : list[Produto]  = iniciar_produto()

    menu(produtos)
