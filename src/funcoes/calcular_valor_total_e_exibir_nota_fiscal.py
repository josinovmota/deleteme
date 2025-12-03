

def calcular_valor_total_e_exibir_nota_fiscal(carrinho):
    if not carrinho:
        print("Ocorreu um erro! o carrinho ainda está vazio")

    # {'produtos': [[{'codigo': 0, 'quantidade': 9, 'nome': 'Arroz', 'preco': 30.0}], [{'codigo': 1, 'quantidade': 9, 'nome': 'Feijao', 'preco': 40.0}]]}

    valor_total = 0

    dicionario_final = {"produtos": []}

    for produto in carrinho['produtos']:
        dicionario_final['produtos'].append({
            "nome": produto['nome'],
            "quantidade": produto['quantidade'],
            "valor": produto['preco'],
            "valorTotalProduto": (produto['quantidade'] * produto['preco'])
        })

    print(f"\n\n{" " * 11}Mercadinho do seu Zé")
    print("-" * 42)
    print(f"{"QTD.":6} {"Produto":20} {"P.Unit":8} {"Total":8}")
    print("-" * 42 + "\n")
    for produto in dicionario_final['produtos']:
        print(f"{produto['quantidade']:<6} {produto['nome']:20} {produto['valor']:<8} {str(produto['valorTotalProduto']).replace(".", ","):8}")
        valor_total += produto['valorTotalProduto']
    print("\n" + "-" * 42)
    print(f"{"TOTAL"} R${valor_total:.2f}")
    print("-" * 42 + "\n")
    return