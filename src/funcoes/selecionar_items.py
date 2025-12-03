import json

def selecionar_items():
    caminho_json = "src/data/data.json"

    carrinho = {"produtos": []}

    with open(caminho_json, "r") as d:
        data = json.load(d)

    if not data:
        print("Ainda não foram adicionados items ao mercadinho!")
        print("Utilize a opção (1) para adicionar items")
        return

    while True:
        print("\nOs items disponíveis são:\n")
        print(f"{"Código":8} {"Nome":8} {"Preço"}")

        for indice, produto in enumerate(data['produtos']):
            print(f"{indice:<8} {produto['nome']:8} R$ {produto['preco']:.2f}")
        print("\n")

        codigo = input("Digite o código do item que você quer colocar no carrinho (Caso queira voltar às opções, digite 'sair'): ")

        if codigo == "'sair'" or codigo == "sair":
            break
        else:
            codigo = int(codigo)

        quantidade = input("Digite a quantidade desse item que você quer comprar (Caso queira voltar às opções, digite 'sair'): ")

        if quantidade == "'sair'" or quantidade == "sair":
            break
        else:
            quantidade = int(quantidade)

        carrinho['produtos'].append(
            {
              "codigo": codigo, "quantidade": quantidade,
              "nome": data['produtos'][codigo]['nome'],
              "preco": data['produtos'][codigo]['preco']
              })

        opcao = int(input("\n(1) Adicionar mais produtos ao carrinho\n(2) Concluir a compra\n\n"))

        match opcao:
            case 1:
                continue
            case 2:
                return carrinho