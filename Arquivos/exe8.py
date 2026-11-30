# Relatório: biblioteca Pandas

# 1. O que é
# Pandas é uma biblioteca gratuita do Python para trabalhar com tabelas. Nos exercícios com .csv, tivemos que usar .split(","), for e if. Com ela, boa parte disso vira um comando.
# Os dois formatos principais são o DataFrame (tabela completa) e a Series (uma coluna, com índice).
# Instalação no terminal: pip install pandas

# 2. Abrir, conferir e salvar
import pandas as pd

df = pd.read_csv("produtos.csv")  # colunas: codigo, descricao, preco

print(df.head())      # primeiras 5 linhas
print(df.describe())  # estatísticas das colunas numéricas

df.to_csv("produtos_novos.csv", index=False)  # sem a coluna de índice

# CSV exportado pelo Excel em português geralmente pede sep=";" e decimal="," no read_csv().

# 3. Filtrar e alterar

# Produtos acima de R$ 50,00
print(df[df["preco"] > 50])

# Nova coluna com 10% de desconto
df["preco_com_desconto"] = df["preco"] * 0.90

# Muda o preço do produto 10 (se não existir, nada acontece)
df.loc[df["codigo"] == 10, "preco"] = 89.90

# 4. Limpar dados

# Remove linhas sem código ou sem preço
df = df.dropna(subset=["codigo", "preco"])

# Mantém a primeira linha de cada código
df = df.drop_duplicates(subset=["codigo"])

# 5. Agrupar e juntar tabelas
# Os dois arquivos abaixo são separados por vírgulas e têm a coluna Cod_Cli.

clientes = pd.read_csv("clientes.txt")
recebimentos = pd.read_csv("recebimentos.txt")

# Total por cliente
print(recebimentos.groupby("Cod_Cli")["Valor_doc"].sum())

# Dados do cliente ao lado de cada recebimento
relatorio = pd.merge(recebimentos, clientes, on="Cod_Cli", how="left")
print(relatorio)

# O how="left" mantém os recebimentos de clientes não cadastrados.

# 6. Conclusão
# Para CRUD e relatórios com CSV, considero o Pandas melhor que o tratamento manual por exigir menos código.
# O cuidado está nos resultados errados sem mensagem de erro: vale conferir com len(df) quantas linhas existem antes e depois de limpar ou juntar dados.