def adicionar_produto(estoque, nome, preco, quantidade):
    estoque[nome] = {"preco": preco, "quantidade": quantidade}


def vender(estoque, nome, qtd):
    if nome not in estoque:
        print(f"{nome} não existe no estoque!")
        return False

    if estoque[nome]["quantidade"] < qtd:
        print(f"Estoque insuficiente de {nome}")
        return False

    estoque[nome]["quantidade"] -= qtd
    print(f"{qtd} unidade(s) de {nome} vendida(s)!")
    return True


def listar(estoque):
    for nome, dados in estoque.items():
        print(f"{nome}: R$ {dados['preco']:.2f} | Qtd: {dados['quantidade']}")


loja = {}

adicionar_produto(loja, "Mouse", 50.0, 4)
adicionar_produto(loja, "Teclado", 150.0, 3)

vender(loja, "Mouse", 4)
vender(loja, "Teclado", 5)
vender(loja, "Monitor", 1)

listar(loja)