# O projeto final consiste no desenvolvimento de um protótipo de Sistema de Controle de Vendas, implementado inteiramente em Python, no qual você poderá escolher a forma de armazenamento de dados que considerar mais adequada, uma vez que o foco está na lógica de desenvolvimento e na qualidade da apresentação do sistema.

# O protótipo deve permitir cadastrar produtos, selecionar itens para venda, calcular o valor total do pedido e exibir um resumo final da compra, simulando o funcionamento básico de um sistema de loja.

# Os dados podem ser armazenados da maneira que você preferir, em listas, arquivos .CSV ou banco de dados, proporcionando a oportunidade de praticar o uso de estruturas de dados, laços de repetição, condicionais e funções.

# ---

Vou usar Json como "Banco de dados" para persistir os dados
logo, serão usados dicionários

Vou querer um identificador para cada pedido afim de não permitir
que o append repita a inserção de registros (Talvez exista um
jeito melhor de fazer isso, mas vou com isso inicialmente)

Cada produto tem um `preço` e cada conjunto de itens para venda tem um `preço_total`

Opções: (1) Cadastrar Produto | (2) Selecionar items para venda | (3) Cacular o valor total dos itens e
exibir algo como uma nota fiscal | (4) Sair

