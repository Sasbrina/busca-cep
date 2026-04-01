import requests 

def validar_cep(cep):
    cep = cep.replace("-", "").replace(".","").strip()

    if not cep.isdigit():
        return None, "Cep deve conter apenas números."
    
    if len(cep) !=8:
        return None, "Cep deve ter 8 dígitos."
    
    return cep, None

def buscar_cep(cep):
    cep, erro = validar_cep(cep)

    if erro: 
        print(f"Erro: {erro}")
        return
    
    url = f"https://viacep.com.br/ws/{cep}/json/"
    resposta = requests.get(url)

    if resposta.status_code == 200:
        dados = resposta.json()

        if "erro" in dados:
            print("CEP não encontrado")
        else:
            print(f"CEP:                 {dados['cep']}")
            print(f"Rua:                  {dados['logradouro']}")
            print(f"Bairro:               {dados['bairro']}")
            print(f"Cidade:               {dados['localidade']}")
            print(f"Estado:               {dados['uf']}")
    else:
        print("Erro ao consultar a API")

while True:
    cep = input("\nDigite o CEP (ou 'sair' para encerrar):")

    if cep.lower() == "sair":
        print("Encerrando...")
        break

    buscar_cep(cep)

