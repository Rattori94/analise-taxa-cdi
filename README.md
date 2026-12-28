# Análise da Taxa CDI

Projeto desenvolvido durante o curso de Python da EBAC.

## Objetivo

Consultar dados da taxa CDI por meio da API do Banco Central, armazenar os registros em um arquivo CSV e gerar uma visualização gráfica da evolução dos valores coletados.

## Tecnologias utilizadas

- Python 3.9
- Requests
- Pandas
- Seaborn
- Matplotlib
- API do Banco Central do Brasil

## Estrutura do projeto

- `extracao.py`: consulta a API e armazena os dados no CSV.
- `visualizacao.py`: carrega os dados e gera o gráfico.
- `analise.py`: coordena a execução das etapas.

## Como executar

Instale as dependências:

```bash
py -3.9 -m pip install numpy==1.23.5 pandas==1.2.4 seaborn==0.11.1 matplotlib==3.5.3 requests==2.25.1
```

Execute:

```bash
py -3.9 analise.py taxa-cdi-grafico
```

O programa gera um arquivo CSV com os registros coletados e uma imagem PNG com o gráfico.
