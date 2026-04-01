from read_csv_file import register_views
from planner import generate_comparison_plan
from sql_renderer import generate_sql_from_plan
from normalized_views import create_normalized_views


def _progress(message: str) -> None:
    print(f"[progress] {message}", flush=True)


def main():
    _progress("Registering raw Spark views")
    spark, _, _ = register_views()

    _progress("Creating normalized comparison views")
    create_normalized_views(spark)
    _progress("Normalized views ready")

    user_question = "Compare row counts by order_date between DS and DE"
    _progress(f"Planner input: {user_question}")
    plan_result = generate_comparison_plan(user_question)
    plan_dict = plan_result.model_dump()

    print("PLAN:")
    print(plan_dict)

    _progress("Generating SQL from plan")
    sql_result = generate_sql_from_plan(plan_dict)
    sql_query = sql_result.sql_query

    print("\nSQL QUERY:")
    print(sql_query)

    _progress("Running SQL in Spark")
    df = spark.sql(sql_query)

    print("\nRESULT:")
    _progress("Displaying query results")
    df.show()


if __name__ == "__main__":
    main()
