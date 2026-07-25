"""
utils.py - Funções utilitárias gerais do projeto.

Este módulo fornece helpers para resolução de caminhos dinâmicos
baseados na raiz do repositório, tornando o código independente do
diretório de trabalho atual do Jupyter.
"""

from pathlib import Path


def get_project_root() -> Path:
    """
    Retorna o caminho absoluto da raiz do projeto (analytics_time/).

    A função navega para cima a partir deste arquivo (src/utils.py)
    até encontrar a raiz do repositório, identificada pela presença
    do arquivo .gitignore ou README.md.

    Returns
    -------
    Path
        Caminho absoluto para a raiz do projeto.

    Examples
    --------
    >>> from src.utils import get_project_root
    >>> root = get_project_root()
    >>> print(root)
    /caminho/para/analytics_time
    """
    # src/utils.py  →  src/  →  analytics_time/
    return Path(__file__).resolve().parent.parent


def get_data_path(subdir: str = "", filename: str = "") -> Path:
    """
    Retorna o caminho absoluto para um arquivo dentro de data/.

    Parameters
    ----------
    subdir : str, optional
        Subdiretório dentro de data/ (ex: "raw" ou "processed").
    filename : str, optional
        Nome do arquivo dentro do subdiretório.

    Returns
    -------
    Path
        Caminho absoluto para o arquivo ou diretório solicitado.

    Examples
    --------
    >>> from src.utils import get_data_path
    >>> get_data_path("raw", "dataset1_trabalho_nao_pago_global.csv")
    PosixPath('.../data/raw/dataset1_trabalho_nao_pago_global.csv')
    """
    root = get_project_root()
    path = root / "data"
    if subdir:
        path = path / subdir
    if filename:
        path = path / filename
    return path


def get_output_path(filename: str = "") -> Path:
    """
    Retorna o caminho absoluto para um arquivo dentro de outputs/.

    Parameters
    ----------
    filename : str, optional
        Nome do arquivo de saída.

    Returns
    -------
    Path
        Caminho absoluto para o arquivo ou diretório de outputs.

    Examples
    --------
    >>> from src.utils import get_output_path
    >>> get_output_path("grafico1_lazer_por_pais.html")
    PosixPath('.../outputs/grafico1_lazer_por_pais.html')
    """
    root = get_project_root()
    path = root / "outputs"
    if filename:
        path = path / filename
    return path
