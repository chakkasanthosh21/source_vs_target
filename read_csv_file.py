from pathlib import Path
from pyspark.sql import DataFrame, SparkSession
from pyspark.sql.types import (
    DoubleType,
    IntegerType,
    StringType,
    StructField,
    StructType,
)

from spark_session import get_spark_session


def _progress(message: str) -> None:
    print(f"[progress] {message}", flush=True)


DS_SALES_SCHEMA = StructType([
    StructField("order_id", StringType(), True),
    StructField("customer_id", StringType(), True),
    StructField("customer_name", StringType(), True),
    StructField("email", StringType(), True),
    StructField("product_id", StringType(), True),
    StructField("product_name", StringType(), True),
    StructField("category", StringType(), True),
    StructField("quantity", IntegerType(), True),
    StructField("unit_price", DoubleType(), True),
    StructField("total_price", DoubleType(), True),
    StructField("order_date", StringType(), True),
    StructField("status", StringType(), True),
    StructField("region", StringType(), True),
])


DE_SALES_SCHEMA = StructType([
    StructField("order_id", StringType(), True),
    StructField("cust_id", StringType(), True),
    StructField("customer_name", StringType(), True),
    StructField("email", StringType(), True),
    StructField("product_id", StringType(), True),
    StructField("product_name", StringType(), True),
    StructField("category", StringType(), True),
    StructField("qty", IntegerType(), True),
    StructField("unit_price", DoubleType(), True),
    StructField("total_amount", DoubleType(), True),
    StructField("order_date", StringType(), True),
    StructField("order_status", StringType(), True),
    StructField("region", StringType(), True),
    StructField("discount_pct", IntegerType(), True),
])


def load_csv_as_dataframe(
    spark: SparkSession,
    file_path: str,
    schema: StructType,
) -> DataFrame:
    df = (
        spark.read
        .option("header", True)
        .schema(schema)
        .csv(file_path)
    )
    return df


def register_views() -> tuple[SparkSession, DataFrame, DataFrame]:
    _progress("Starting Spark session")
    spark = get_spark_session()
    _progress("Spark session ready")

    project_root = Path(__file__).resolve().parent
    ds_path = str(project_root / "data" / "ecommerce_dataset_A.csv")
    de_path = str(project_root / "data" / "ecommerce_dataset_B.csv")

    _progress(f"Loading DS CSV: {ds_path}")
    ds_df = load_csv_as_dataframe(spark, ds_path, DS_SALES_SCHEMA)
    _progress("DS DataFrame created")

    _progress(f"Loading DE CSV: {de_path}")
    de_df = load_csv_as_dataframe(spark, de_path, DE_SALES_SCHEMA)
    _progress("DE DataFrame created")

    _progress("Registering temp view: ds_sales")
    ds_df.createOrReplaceTempView("ds_sales")
    _progress("Registering temp view: de_sales")
    de_df.createOrReplaceTempView("de_sales")
    _progress("Raw temp views ready")

    return spark, ds_df, de_df
