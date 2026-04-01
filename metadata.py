from pyspark.sql import DataFrame


def extract_safe_schema(df: DataFrame, table_name: str) -> dict:
    return {
        "table_name": table_name,
        "columns": [
            {"name": field.name, "type": str(field.dataType)}
            for field in df.schema.fields
        ]
    }


def build_metadata_catalog(ds_df: DataFrame, de_df: DataFrame) -> dict:
    return {
        "ds_sales": extract_safe_schema(ds_df, "ds_sales"),
        "de_sales": extract_safe_schema(de_df, "de_sales"),
    }

