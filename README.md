# Analise de Livros - Niveis 1, 2 e 3

Projeto de pratica em Python com `pandas`, dividido em 3 niveis:

- **Nivel 1**: exploracao inicial do dataset
- **Nivel 2**: limpeza e transformacao de dados
- **Nivel 3**: analises com `groupby` e `pivot_table`

## Arquivos do projeto

- `arquivo.py`: script principal
- `livros.csv`: dataset de entrada
- `livros_analisados.xlsx`: arquivo de saida gerado pelo script

## Requisitos

- Python 3.11+
- pandas

Instalacao:

```bash
pip install pandas
```

## Como executar

Na pasta do projeto:

```bash
python arquivo.py
```

Se o comando `python` nao funcionar no Windows (alias da Microsoft Store), use:

```powershell
C:/Users/name/AppData/Local/Microsoft/WindowsApps/python3.11.exe "c:/Users/name/OneDrive/Área de Trabalho/atividade/exercicio/arquivo.py"
```

## O que o script faz

### Nivel 1 - Exploracao inicial

- carrega `livros.csv` com `sep=";"`
- mostra `shape`, `head()`, `info()`, `describe()`
- monta tabela de nulos por coluna
- identifica livros com `paginas == 0`
- conta livros publicados por ano

### Nivel 2 - Limpeza e transformacao

- converte `ano` e `paginas` para numerico
- trata valores invalidos/nulos com mediana
- remove livros com `paginas <= 0`
- cria `faixa_paginas` (`Curto`, `Medio`, `Longo`)
- cria coluna `decada`

### Nivel 3 - Analises

- quantidade por `faixa_paginas`
- media de paginas por `decada`
- quantidade de livros por `decada`
- tabela cruzada `decada x faixa_paginas`
- top 10 livros com mais paginas (quando existe coluna `titulo`)

## Saida

Ao final, o script exporta:

- `livros_analisados.xlsx`

## Erros comuns

- **FileNotFoundError de `livros.csv`**:
  - confirme que o arquivo esta na mesma pasta do `arquivo.py`
  - confirme o nome exato: `livros.csv`
- **Python nao encontrado**:
  - use o caminho completo do `python3.11.exe` (comando acima)
