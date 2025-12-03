import json

def adicionar_ao_json(produto):
    caminho_json = "src/data/data.json"

    with open(caminho_json, "r") as d:
        try:
            data = json.load(d)
        except:
            data = None

    with open(caminho_json, "w") as d:
        if not data:
            produtos = {'produtos': []}

            produtos['produtos'].append(produto)

            json.dump(produtos, d)

            return

        if data:
            data['produtos'].append(produto)

            json.dump(data, d)

            return