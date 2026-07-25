# Analytics Time - Análise de Uso do Tempo

Projeto de análise de dados sobre uso do tempo com foco em desigualdade de gênero: trabalho não pago, lazer e trabalho doméstico por país.

## Estrutura do Projeto

```text
analytics_time/
├── .gitignore               ← Ignora venv/, .ipynb_checkpoints/, __pycache__/, etc.
├── README.md                ← Documentação principal
├── requirements.txt         ← Dependências do projeto
├── data/
│   ├── raw/                 ← Dados brutos baixados sem alteração
│   └── processed/           ← Dados limpos e tratados
├── notebooks/
│   ├── 01_coleta.ipynb      ← Download dos datasets brutos
│   ├── 02_limpeza.ipynb     ← Limpeza, validação e salvamento
│   └── 03_visualizacao.ipynb← Análise exploratória e gráficos
├── outputs/                 ← Gráficos HTML e relatórios gerados
└── src/                     ← Funções auxiliares Python reutilizáveis
    ├── __init__.py
    ├── utils.py             ← Resolução de caminhos via pathlib
    └── data_cleaning.py     ← Funções de limpeza e validação de schema
```

## Como Usar

### 1. Instalar dependências

```powershell
# Ative o ambiente virtual(windows)
.\venv312\Scripts\Activate.ps1

# Instale as dependências
python -m pip install -r requirements.txt

# Abra o Jupyter Lab (opcional)
jupyter lab
```

### 2. Executar os notebooks em ordem

1. `notebooks/01_coleta.ipynb` — Baixa os datasets brutos e salva em `data/raw/`
2. `notebooks/02_limpeza.ipynb` — Limpa, valida e salva em `data/processed/`
3. `notebooks/03_visualizacao.ipynb` — Gera gráficos e análises

> **Nota:** Os notebooks usam `pathlib` + `src.utils` para resolver caminhos dinamicamente. Eles funcionam independentemente de onde o Jupyter for iniciado.


## Fontes de Dados

| Dataset | Descrição | Fonte |
|---------|-----------|-------|
| `dataset1_trabalho_nao_pago_global.csv` | Horas de trabalho não pago por país (rural/urbano, por sexo) | Our World in Data |
| `dataset2_lazer_por_pais.csv` | Minutos de lazer por dia (homens vs mulheres, OCDE) | Our World in Data |
| `dataset3_domestico_feminino_global.csv` | Horas de trabalho doméstico feminino por país | Our World in Data |

## Módulo `src/`

O módulo `src/` centraliza funções reutilizáveis:

- **`src/utils.py`** — Helpers para caminhos dinâmicos (`get_project_root`, `get_data_path`, `get_output_path`)
- **`src/data_cleaning.py`** — Funções de limpeza (`limpar_df1`, `limpar_df2`, `limpar_df3`) com validação de schema automática

## Principais Insights

- Em todos os países analisados, mulheres têm menos tempo de lazer que homens.
- O maior gap de trabalho doméstico está na Tunísia, onde mulheres trabalham 5,3 horas por dia, contra 0,7 horas dos homens.
- O único país onde a diferença de lazer entre homens e mulheres é menor que 5 minutos por dia é [Noruega] — sugerindo maior equidade na distribuição do tempo livre.

## Limitações e Considerações

- **Representatividade geográfica**: os dados do Our World in Data têm cobertura
  desigual - países de renda baixa e regiões como África Subsaariana e Sul da Ásia
  estão sub-representados ou ausentes em alguns datasets.

- **Médias nacionais ocultam desigualdades internas**: os valores refletem médias
  por país. Diferenças rurais/urbanas, por renda ou por escolaridade não estão
  capturadas nos gráficos principais.

- **Autodeclaração**: pesquisas de uso do tempo dependem de diários e recordação
  dos participantes, o que pode subestimar atividades rotineiras (ex: cuidados
  informais com crianças).

- **Período dos dados**: os datasets cobrem predominantemente 2000–2019. Padrões
  pós-pandemia (2020+) podem diferir significativamente, especialmente em trabalho
  remoto e divisão doméstica.

- **Categorias culturais**: o que uma pesquisa classifica como "lazer" em um país
  pode ter significado diferente em outro contexto cultural.