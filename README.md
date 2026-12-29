# Mpox Brasil — Análise Epidemiológica (2022–2026)

Análise exploratória das notificações de Mpox no Brasil entre 2022 e 2026, com foco na evolução recente da doença e na distribuição dos casos entre as unidades federativas.

O projeto utiliza dados públicos de vigilância epidemiológica do Ministério da Saúde e estimativas populacionais do IBGE. A análise busca compreender o comportamento temporal dos casos confirmados, seu perfil demográfico e a situação epidemiológica de Minas Gerais.

## Objetivos

- Investigar a evolução anual e mensal dos casos confirmados.
- Comparar a distribuição geográfica e as taxas de incidência entre estados.
- Analisar o perfil etário, o sexo e a raça/cor dos registros.
- Avaliar os indicadores de hospitalização, internação em UTI e mortalidade.
- Investigar o crescimento das notificações em 2026 e o cenário de Minas Gerais.

## Tecnologias

- **Python** — linguagem utilizada na análise.
- **Polars** — ingestão, tratamento e agregação dos dados.
- **Matplotlib e Seaborn** — visualização de dados.
- **Jupyter Notebook** — ambiente de análise e documentação.
- **uv** — gerenciamento do ambiente e das dependências.

## Estrutura do projeto

```text
.
├── data/
│   └── raw/
├── notebooks/
│   └── analise-mpox.ipynb
├── pyproject.toml
├── README.md
└── LICENSE
```

## Fontes de dados

| Fonte | Utilização |
| --- | --- |
| [OpenDataSUS — Mpox](https://dadosabertos.saude.gov.br/dataset/mpox) | Microdados de notificações e investigações |
| [Dicionário de dados de Mpox](https://s3.sa-east-1.amazonaws.com/ckan.saude.gov.br/mpox/dicionario_de_dados_mpox.pdf) | Interpretação das variáveis |
| [IBGE — Estimativas populacionais de 2026](https://ftp.ibge.gov.br/Estimativas_de_Populacao/Estimativas_2026/estimativa_dou_2026.pdf) | Cálculo das taxas por 100 mil habitantes |

A versão analisada contém **83.035 registros de notificações**, dos quais **16.945** possuem classificação laboratorial confirmada. A cobertura observada termina em 9 de dezembro de 2026.

## Como executar

1. Instale o [uv](https://docs.astral.sh/uv/) e sincronize o ambiente na raiz do repositório:

   ```bash
   uv sync
   ```

   Caso as dependências ainda não estejam declaradas no projeto:

   ```bash
   uv add polars matplotlib seaborn ipykernel matplotlib-inline
   ```

2. Baixe os CSVs anuais no OpenDataSUS e extraia os arquivos em `data/raw/`:

   ```text
   MPX_2022_OPENDATASUS.csv
   MPX_2023_OPENDATASUS.csv
   MPX_2024_OPENDATASUS.csv
   MPX_2025_OPENDATASUS.csv
   MPX_2026_OPENDATASUS.csv
   ```

3. Abra [analise-mpox.ipynb](notebooks/analise-mpox.ipynb) no VS Code, selecione o kernel do ambiente virtual `.venv` e execute as células em ordem.

O notebook contém as visualizações e interpretações dos resultados. A API do SUS não é necessária para a execução desta versão.

## Principais resultados

| Indicador | Resultado na base analisada |
| --- | ---: |
| Notificações confirmadas em 2022 | 10.633 |
| Notificações confirmadas em 2026 (até 09/12) | 2.468 |
| Crescimento de janeiro a novembro de 2026 em relação ao mesmo período de 2025 | 131,8% |
| Notificações confirmadas em novembro de 2026 | 1.488 |
| Notificações confirmadas em Minas Gerais no período | 965 |

O crescimento registrado em 2026, particularmente em novembro, concentra-se em São Paulo, Rio de Janeiro e Ceará. Os resultados indicam mudanças no volume de notificações confirmadas, mas não permitem estabelecer causas ou concluir que a transmissibilidade ou a gravidade da doença aumentou.

## Limitações

- A cobertura de 2026 é parcial e sujeita a revisões.
- Os registros correspondem a notificações, não necessariamente a pessoas únicas.
- Os campos clínicos e demográficos apresentam valores ausentes ou ignorados.
- As taxas de incidência utilizam estimativas populacionais de 2026 e não foram extrapoladas para os anos anteriores.
- A análise é descritiva e não estabelece relações causais.

## Autor

**Abdiel Souza** — Tecnólogo em Ciência de Dados.

## Licença

O código do projeto é disponibilizado sob a [licença MIT](LICENSE).

Os dados utilizados pertencem às respectivas fontes públicas e permanecem sujeitos aos termos de uso e às condições de disponibilização de cada fonte. A licença do código não altera os direitos ou as condições aplicáveis aos dados de terceiros.
