
from pathlib import Path

import polars as pl


RAW_DIR = Path("../data/raw").resolve()

YEARS = (2022, 2023, 2024, 2025, 2026)


def load_year(year: int) -> pl.LazyFrame:
    """
    Carrega os dados de um determinado ano como LazyFrame.
    """

    if year not in YEARS:
        raise ValueError(f"Ano não suportado: {year}")

    file_path = RAW_DIR / f"MPX_{year}_OPENDATASUS.csv"

    if not file_path.exists():
        raise FileNotFoundError(file_path)

    return pl.scan_csv(
        file_path,
        separator=";",
        encoding="utf8",
        infer_schema=False,
        try_parse_dates=False,
        null_values=["", " "],
    ).with_columns(
        pl.lit(year).cast(pl.UInt16).alias("source_year")
    )


def load_all() -> pl.LazyFrame:
    """
    Carrega e concatena os arquivos de todos os anos.
    """

    frames = [
        load_year(year)
        for year in YEARS
    ]

    return pl.concat(
        frames,
        how="diagonal_relaxed",
    )
