import requests
import json

# A URL da PokeAPI para a berry chesto
url = "https://pokeapi.co/api/v2/berry/chesto/"

try:
    response = requests.get(url)
    response.raise_for_status() # Garante que a requisição funcionou
    
    # Converte o JSON em um dicionário Python (igual ao slide da aula)
    data = response.json()

    with open("dados_berry_chesto.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    print("Dados coletados e salvos com sucesso!")
    print(f"Nome da berry: {data['name']}")
    print(f"Id da berry: {data['id']}")
    
except Exception as e:
    print(f"Erro ao coletar dados: {e}")