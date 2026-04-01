from pyspark.sql import SparkSession

from read_csv_file import register_views


def create_normalized_views(spark: SparkSession | None = None) -> SparkSession:
    # Reuse an existing Spark session when one has already loaded the raw views.
    if spark is None:
        spark, _, _ = register_views()

    spark.sql("""
        CREATE OR REPLACE TEMP VIEW ds_sales_norm AS
        SELECT
            order_id,
            customer_id,
            customer_name,
            email,
            product_id,
            product_name,
            category,
            quantity,
            unit_price,
            total_price,
            to_date(order_date) AS order_date,
            status,
            region
        FROM ds_sales
    """)

    spark.sql("""
        CREATE OR REPLACE TEMP VIEW de_sales_norm AS
        SELECT
            order_id,
            cust_id AS customer_id,
            customer_name,
            email,
            product_id,
            product_name,
            category,
            qty AS quantity,
            unit_price,
            total_amount AS total_price,
            to_date(order_date) AS order_date,
            order_status AS status,
            region
        FROM de_sales
    """)

    return spark
