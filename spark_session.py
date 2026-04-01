import os
from pathlib import Path

from pyspark.sql import SparkSession


def _append_jvm_option(env_name: str, option: str) -> None:
    current_value = os.environ.get(env_name, "")
    if option in current_value:
        return
    os.environ[env_name] = f"{current_value} {option}".strip()


def _ensure_submit_conf(conf_key: str, conf_value: str) -> None:
    conf_entry = f"{conf_key}={conf_value}"
    submit_args = os.environ.get("PYSPARK_SUBMIT_ARGS", "pyspark-shell").strip()
    if conf_entry in submit_args:
        return

    if submit_args.endswith("pyspark-shell"):
        os.environ["PYSPARK_SUBMIT_ARGS"] = f"--conf {conf_entry} {submit_args}"
    else:
        os.environ["PYSPARK_SUBMIT_ARGS"] = f"--conf {conf_entry} {submit_args} pyspark-shell"


def _configure_log4j2() -> None:
    config_path = Path(__file__).resolve().parent / "log4j2.properties"
    log4j2_option = f"-Dlog4j2.configurationFile=file:{config_path}"
    _append_jvm_option("SPARK_SUBMIT_OPTS", log4j2_option)
    _ensure_submit_conf("spark.driver.extraJavaOptions", log4j2_option)
    _ensure_submit_conf("spark.executor.extraJavaOptions", log4j2_option)


def get_spark_session(app_name: str = "metadata-catalog") -> SparkSession:
    os.environ.setdefault("SPARK_LOCAL_IP", "127.0.0.1")
    os.environ.setdefault("SPARK_LOCAL_HOSTNAME", "localhost")
    _configure_log4j2()

    spark = (
        SparkSession.builder
        .appName(app_name)
        .config("spark.driver.host", "127.0.0.1")
        .config("spark.driver.bindAddress", "127.0.0.1")
        .config("spark.ui.showConsoleProgress", "false")
        .getOrCreate()
    )
    spark.sparkContext.setLogLevel("ERROR")
    return spark
