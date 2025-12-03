from src.funcoes.cadastrar_produto import cadastrar_produto
from src.funcoes.calcular_valor_total_e_exibir_nota_fiscal import calcular_valor_total_e_exibir_nota_fiscal
from src.funcoes.selecionar_items import selecionar_items

def exibir_opcoes():
    carrinho = None

    while True:
        print(f"\n{" " * 17} Bem-vindo ao mercadinho do seu Zé")
        print("=" * 69)
        print("\nEscolha a opção que mais te agrada:\n")
        print("(1) Cadastrar produto")
        print("(2) Selecionar items para venda")
        print("(3) Calcular valor total dos items selecionados e exibir nota fiscal")
        print("(4) Sair\n")
        print("=" * 69 + "\n")

        escolha = str(input("Qual a opção desejada? "))

        match escolha:
            case "1":
                cadastrar_produto()
            case "2":
                carrinho = selecionar_items()
            case "3":
                calcular_valor_total_e_exibir_nota_fiscal(carrinho)
                break
            case "4":
                break
            case _:
                print(f"A opção {escolha} não existe")