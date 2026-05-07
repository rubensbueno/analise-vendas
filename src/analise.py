import pandas as pd

pd.options.display.float_format = '{:,.2f}'.format
pd.set_option('display.max_rows', 100)
pd.set_option('display.max_columns', None)

# carregar dados
df = pd.read_csv('data/vendas.csv')

# converter data
df['data_competencia'] = pd.to_datetime(df['data_competencia'])

# criar coluna de mês
df['mes'] = df['data_competencia'].dt.to_period('M')

print(df.head())

## Volume_faturado

ranking_produtos = (
    df.groupby('produto')['Volume_faturado']
    .sum()
    .sort_values(ascending=False)
)

print("\nRanking de Produtos:")
print(ranking_produtos.head(10))

## Faturamento_mensal

faturamento_mensal = (
    df.groupby('mes')['Receita_faturada']
    .sum()
)

print("\nFaturamento Mensal:")
print(faturamento_mensal)

##Ticket médio por cliente

ticket_medio = (
    df.groupby('cpf_cnpj')['Receita_faturada']
    .sum()
    .mean()
)

print("\nTicket Médio por Cliente:")
print(ticket_medio)

## Top produtos por faturamento

top_faturamento = (
    df.groupby('produto')['Receita_faturada']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop Produtos por Faturamento:")
print(top_faturamento)

#Canais que mais vendem

canal_vendas = (
    df.groupby('canal_1')['Receita_faturada']
    .sum()
    .sort_values(ascending=False)
)

print("\nFaturamento por Canal:")
print(canal_vendas)

## TOP 10 FABRICAS POR FATURAMENTO

top10_categoria = (
    df.groupby(['fabrica', 'produto'])['Volume_faturado']
    .sum()
    .reset_index()
    .sort_values(['fabrica', 'Volume_faturado'], ascending=[True, False])
)

top10_categoria = top10_categoria.groupby('fabrica').head(10)

print("\nTop 10 Produtos por Categoria (Fábrica):")
print(top10_categoria)
print(top10_categoria.sort_values(['fabrica', 'Volume_faturado'], ascending=[True, False]))

##Top Clientes

top_clientes = (
    df.groupby('cpf_cnpj')['Receita_faturada']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop Clientes:")
print(top_clientes)
print("\nAnálise Top 10 por Categoria:")