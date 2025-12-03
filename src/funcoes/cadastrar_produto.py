from src.funcoes.adicionar_ao_json import adicionar_ao_json

def cadastrar_produto():
    while True:
        produto = {}

        # Input
        nome = input("Digite o nome do produto: ")
        preco = float(input("Digite o valor do produto: R$ "))

        # Formatacao
        nome = nome.lower()
        nome = nome.replace(nome[0], nome[0].upper())

        # Adiciona ao dicionario
        produto["nome"] = nome
        produto["preco"] = preco

        adicionar_ao_json(produto)

        # Opcoes
        opcao = int(input("1) Adicionar mais um produto\n(2) Sair\n\n"))

        match opcao:
            case 1:
                continue
            case 2:
                break