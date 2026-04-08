import pandas as pd


def cabecalho_nivel(numero, titulo):
    print("\n" + "=" * 60)
    print(f"NIVEL {numero} - {titulo}")
    print("=" * 60)


# 1. CARREGAR O DATASET
cabecalho_nivel(1, "EXPLORACAO INICIAL")
df = pd.read_csv("livros.csv", sep=";")
print(f"Shape: {df.shape}")  # (linhas, colunas)
print(df.head())

# 2. EXPLORACAO INICIAL
df.info()
print(df.describe(include="all"))

# 3. NULOS POR COLUNA (TABELA RESUMO)
resumo_nulos = (
    df.isnull()
    .sum()
    .reset_index(name="qtd_nulos")
    .rename(columns={"index": "coluna"})
)
print(resumo_nulos)

# 4. LIVROS COM 0 PAGINAS
livros_zero_paginas = df[df["paginas"] == 0]
print("Quantidade com 0 paginas:", len(livros_zero_paginas))
print(livros_zero_paginas)

# 5. LIVROS PUBLICADOS POR ANO (ORDENADO)
livros_por_ano = df["ano"].value_counts().sort_index()
print(livros_por_ano)

# 6. LIMPEZA
cabecalho_nivel(2, "LIMPEZA E TRANSFORMACAO")
df["ano"] = pd.to_numeric(df["ano"], errors="coerce")
df["paginas"] = pd.to_numeric(df["paginas"], errors="coerce")

df["ano"] = df["ano"].fillna(df["ano"].median()).astype(int)
df["paginas"] = df["paginas"].fillna(df["paginas"].median())

df_limpo = df[df["paginas"] > 0].copy()

# 7. TRANSFORMACAO
def faixa_paginas(n):
    if n < 150:
        return "Curto"
    elif n <= 350:
        return "Medio"
    else:
        return "Longo"


df_limpo["faixa_paginas"] = df_limpo["paginas"].apply(faixa_paginas)
df_limpo["decada"] = (df_limpo["ano"] // 10) * 10
print(df_limpo[["ano", "paginas", "faixa_paginas", "decada"]].head())

# 8. ANALISE
cabecalho_nivel(3, "ANALISES")

# 8.1 Quantidade de livros por faixa de paginas
qtd_por_faixa = df_limpo["faixa_paginas"].value_counts()
print("\nQuantidade de livros por faixa de paginas:")
print(qtd_por_faixa)

# 8.2 Media de paginas por decada
media_paginas_decada = (
    df_limpo.groupby("decada")["paginas"]
    .mean()
    .sort_index()
)
print("\nMedia de paginas por decada:")
print(media_paginas_decada)

# 8.3 Quantidade de livros por decada
qtd_livros_decada = (
    df_limpo.groupby("decada")
    .size()
    .sort_index()
)
print("\nQuantidade de livros por decada:")
print(qtd_livros_decada)

# 8.4 Tabela cruzada: decada x faixa de paginas
pivot_decada_faixa = pd.pivot_table(
    df_limpo,
    index="decada",
    columns="faixa_paginas",
    values="paginas",
    aggfunc="count",
    fill_value=0,
)
print("\nTabela cruzada (decada x faixa_paginas):")
print(pivot_decada_faixa)

# 8.5 Top 10 livros com mais paginas (se houver coluna 'titulo')
if "titulo" in df_limpo.columns:
    top_10_paginas = (
        df_limpo[["titulo", "paginas", "ano"]]
        .sort_values("paginas", ascending=False)
        .head(10)
    )
    print("\nTop 10 livros com mais paginas:")
    print(top_10_paginas)

# 9. EXPORTAR
df_limpo.to_excel("livros_analisados.xlsx", index=False)
print("Arquivo exportado com sucesso!")
