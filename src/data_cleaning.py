"""
data_cleaning.py - Funções de limpeza e validação de dados.

Este módulo centraliza a lógica de renomeação de colunas, remoção
de nulos e validação de schema dos DataFrames, extraída dos notebooks
para facilitar reuso e testes.
"""

import pandas as pd


# ---------------------------------------------------------------------------
# Mapeamentos de colunas
# ---------------------------------------------------------------------------

COLUNAS_DF1 = {
    "entity": "pais",
    "code": "codigo",
    "year": "ano",
    "_5_4_1__sl_dom_tspd__15_years_old_and_over__rural__female": "horas_rural_feminino",
    "_5_4_1__sl_dom_tspd__15_years_old_and_over__urban__female": "horas_urbano_feminino",
    "_5_4_1__sl_dom_tspd__15_years_old_and_over__urban__male": "horas_urbano_masculino",
    "_5_4_1__sl_dom_tspd__15_years_old_and_over__rural__male": "horas_rural_masculino",
}

COLUNAS_DF2 = {
    "entity": "pais",
    "code": "codigo",
    "year": "ano",
    "minutes_spent_on_leisure__women__oecd_gender_data__2020": "minutos_lazer_feminino",
    "minutes_spent_on_leisure__men__oecd_gender_data__2020": "minutos_lazer_masculino",
    "population_historical": "populacao",
    "owid_region": "regiao",
}

COLUNAS_DF3 = {
    "entity": "pais",
    "code": "codigo",
    "year": "ano",
    "_5_4_1__sl_dom_tspd__15_years_old_and_over__all_areas__female": "horas_domestico_feminino",
    "_5_4_1__sl_dom_tspd__15_years_old_and_over__all_areas__male": "horas_domestico_masculino",
}


# ---------------------------------------------------------------------------
# Funções de limpeza
# ---------------------------------------------------------------------------

def limpar_df1(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpa e renomeia o Dataset 1 (Trabalho não pago por país).

    - Renomeia colunas para português
    - Remove linhas com valores nulos

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame bruto lido de data/raw/dataset1_trabalho_nao_pago_global.csv.

    Returns
    -------
    pd.DataFrame
        DataFrame limpo e validado.
    """
    df_clean = df.rename(columns=COLUNAS_DF1).dropna()
    _validar_schema(
        df_clean,
        colunas_obrigatorias=["pais", "codigo", "ano",
                               "horas_rural_feminino", "horas_urbano_feminino",
                               "horas_urbano_masculino", "horas_rural_masculino"],
        colunas_numericas=["horas_rural_feminino", "horas_urbano_feminino",
                           "horas_urbano_masculino", "horas_rural_masculino"],
        nome="df1",
    )
    return df_clean


def limpar_df2(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpa e renomeia o Dataset 2 (Lazer: homens vs mulheres por país).

    - Renomeia colunas para português

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame bruto lido de data/raw/dataset2_lazer_por_pais.csv.

    Returns
    -------
    pd.DataFrame
        DataFrame limpo e validado.
    """
    df_clean = df.rename(columns=COLUNAS_DF2)
    _validar_schema(
        df_clean,
        colunas_obrigatorias=["pais", "codigo", "ano",
                               "minutos_lazer_feminino", "minutos_lazer_masculino",
                               "populacao", "regiao"],
        colunas_numericas=["minutos_lazer_feminino", "minutos_lazer_masculino", "populacao"],
        nome="df2",
    )
    return df_clean


def limpar_df3(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpa e renomeia o Dataset 3 (Trabalho doméstico feminino por país).

    - Renomeia colunas para português

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame bruto lido de data/raw/dataset3_domestico_feminino_global.csv.

    Returns
    -------
    pd.DataFrame
        DataFrame limpo e validado.
    """
    df_clean = df.rename(columns=COLUNAS_DF3)
    _validar_schema(
        df_clean,
        colunas_obrigatorias=["pais", "codigo", "ano",
                               "horas_domestico_feminino", "horas_domestico_masculino"],
        colunas_numericas=["horas_domestico_feminino", "horas_domestico_masculino"],
        nome="df3",
    )
    return df_clean


# ---------------------------------------------------------------------------
# Validação de schema (contrato de dados)
# ---------------------------------------------------------------------------

def _validar_schema(
    df: pd.DataFrame,
    colunas_obrigatorias: list[str],
    colunas_numericas: list[str],
    nome: str = "DataFrame",
) -> None:
    """
    Valida o schema de um DataFrame após a limpeza.

    Verifica:
    - Presença de todas as colunas obrigatórias
    - Ausência de nulos nas colunas numéricas
    - Tipos numéricos corretos

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame a validar.
    colunas_obrigatorias : list[str]
        Lista de nomes de colunas que devem existir no DataFrame.
    colunas_numericas : list[str]
        Colunas que devem ser numéricas (int ou float) e sem nulos.
    nome : str
        Nome do DataFrame (para mensagens de erro).

    Raises
    ------
    ValueError
        Se qualquer validação falhar.
    """
    # 1. Verificar presença de colunas
    faltando = [c for c in colunas_obrigatorias if c not in df.columns]
    if faltando:
        raise ValueError(f"[{nome}] Colunas ausentes após limpeza: {faltando}")

    # 2. Verificar nulos em colunas numéricas
    for col in colunas_numericas:
        nulos = df[col].isnull().sum()
        if nulos > 0:
            raise ValueError(
                f"[{nome}] Coluna '{col}' possui {nulos} valor(es) nulo(s) "
                "após limpeza. Verifique o pipeline."
            )

    # 3. Verificar tipos numéricos
    for col in colunas_numericas:
        if not pd.api.types.is_numeric_dtype(df[col]):
            raise ValueError(
                f"[{nome}] Coluna '{col}' deveria ser numérica, "
                f"mas é do tipo '{df[col].dtype}'."
            )

    print(f"[OK] [{nome}] Schema validado: {df.shape[0]} linhas, {df.shape[1]} colunas.")
