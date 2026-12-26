import os
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
#Extração dos dados - E
df=pd.read_csv(PROJECT_DIR/"data"/"sales.csv")#dataframe panda pra ler o csv

#Diagnóstico
print(df.head())#primeiras linhas da tabela
print(df.shape)#mostra tamanho da  tabela
print(df.dtypes)#msotra tipo de dados das colunas
print("-" * 30)

#Transformação - T
df["data"] = pd.to_datetime(df["data"], errors="coerce")#converte coluna data para o formato data do pandas. coerce transforma invalikdas em Nat
df["mes"] = df["data"].dt.to_period("M").astype(str)#cria coluna mes como str
df["status"] = df["status"].str.strip().str.lower()#remove espaços e padroniza pra minusculo
df = df.drop_duplicates()#remove linhas duplicadas
df["receita"]=df["quantidade"]*df["preco_unitario"]#cria tabela receitando calculando faturamento

#Carregamento dos dados - L
os.makedirs(PROJECT_DIR /"data_processed", exist_ok=True)#cria pasta de saída se não existe
df.to_csv(PROJECT_DIR/"data_processed"/"sales_clean.csv", index=False, decimal=",", sep=";")#salva dataframe limpo num csv novo. index false evita coluna extra de numeros sem nome
print("Operação completada com sucesso!. O dado limpo foi salvo em 'data-pilot/sales_clean.csv'")