import polars as pl


METADATA_COLUMNS = (
    "source_year",
    "arquivo",
    "dt_criacao_registro",
)


DATE_COLUMNS = (
    "dt_notific",
    "dt_sin_pri",
    "dt_coleta",
    "data_vacina",
    "dt_interna",
    "dt_evolucao",
    "dt_conclusao",
)


def dataset_overview(lf: pl.LazyFrame) -> pl.DataFrame:
    schema = lf.collect_schema()

    return lf.select(
        pl.len().alias("total_rows"),
        pl.lit(len(schema)).alias("total_columns"),
    ).collect()


def records_by_year(lf: pl.LazyFrame) -> pl.DataFrame:
    return (
        lf.group_by("source_year")
        .agg(
            pl.len().alias("total_records")
        )
        .with_columns(
            (
                pl.col("total_records") / pl.col("total_records").sum() * 100
            ).round(2).alias("percentage")
        )
        .sort("source_year")
        .collect()
    )


def schema_report(lf: pl.LazyFrame) -> pl.DataFrame:
    schema = lf.collect_schema()

    return pl.DataFrame({
        "column": list(schema.keys()),
        "dtype": [
            str(dtype) for dtype in schema.values()
        ],
    })


def missing_values_report(lf: pl.LazyFrame) -> pl.DataFrame:
    return (
        lf.select(
            (pl.all().null_count() / pl.len()).round(2)
        )
        .unpivot(
            variable_name="column",
            value_name="missing_percentage",
        )
        .sort(
            "missing_percentage",
            descending=True,
        )
        .collect()
    )


def category_report(lf: pl.LazyFrame, column: str) -> pl.DataFrame:
    return (
        lf.group_by(column)
        .agg(pl.len().alias("count"))
        .with_columns(
            (
                pl.col("count") / pl.col("count").sum() * 100
            ).round(2).alias("percentage")
        )
        .sort("count", descending=True)
        .collect()
    )


def get_data_columns(lf: pl.LazyFrame) -> list[str]:
    return [
        column for column in lf.collect_schema().names() if column not in METADATA_COLUMNS
    ]


def duplicate_records(lf: pl.LazyFrame) -> pl.LazyFrame:
    columns = get_data_columns(lf)

    return (
        lf.group_by(columns)
        .agg(pl.len().alias("occurrences"))
        .filter(pl.col("occurrences") > 1)
        .sort("occurrences", descending=True)
    )


def duplicates_report(lf: pl.LazyFrame) -> pl.DataFrame:
    return (
        duplicate_records(lf)
        .select(
            pl.len().alias("duplicate_groups"),
            pl.col("occurrences").sum().alias("affected_records"),
            (pl.col("occurrences") - 1).sum().alias("excess_records"),
        )
        .collect()
    )


def duplicate_rate(lf: pl.LazyFrame) -> float:
    total = lf.select(pl.len()).collect().item()
    excess = duplicates_report(lf).get_column("excess_records").item()

    if total == 0:
        return 0.0

    return round((excess / total) * 100, 4)


def invalid_dates_report(lf: pl.LazyFrame) -> pl.DataFrame:
    expressions = []

    for column in DATE_COLUMNS:
        original = pl.col(column)
        parsed = original.str.strptime(pl.Date, format="%d/%m/%Y", strict=False)
        invalid = (original.is_not_null() & parsed.is_null())

        expressions.append(invalid.sum().alias(column))

    return (
        lf.select(expressions)
        .unpivot(
            variable_name="column",
            value_name="invalid_dates",
        )
        .sort("invalid_dates", descending=True)
        .collect()
    )


def temporal_inconsistencies(lf: pl.LazyFrame, startcol: str, endcol: str) -> pl.LazyFrame:
    start = pl.col(startcol).str.strptime(pl.Date, format="%d/%m/%Y", strict=False)
    end = start = pl.col(endcol).str.strptime(pl.Date, format="%d/%m/%Y", strict=False)

    return (
        lf.with_columns((end - start).dt.total_days().alias("interval_days"))
        .filter(pl.col("interval_days") < 0)
    )