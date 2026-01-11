import requests
import pandas as pd

colaboradores : list = []

with open("colaboradores.txt", "r", encoding="utf-8") as arquivo:
    
    try:
        resposta = requests.get("https://economia.awesomeapi.com.br/last/USD-BRL")
        resposta.raise_for_status()
        dados = resposta.json()
        dolar = float(dados["USDBRL"]["bid"])
    except requests.exceptions.RequestException as e:
        print(f"Erro de conexão com a API: {e}")
        dolar = 5.50
    
    for linha in arquivo:
        colaborador = {}
        dados_colaborador = linha.strip().split(",")
        nome = dados_colaborador[0]
        cargo = dados_colaborador[1]
        salario_dolar = float(dados_colaborador[2])
        salario_real = salario_dolar * dolar
        
        colaborador["nome"] = nome
        colaborador["cargo"] = cargo
        colaborador["salario"] = salario_real
        
        colaboradores.append(colaborador)
        
df = pd.DataFrame(colaboradores)

try:
    df.to_excel("colaboradores.xlsx", index=False)
    print("Planilha gerada com sucesso!")
except Exception as e:
    print(f"Erro: {e}")


        
