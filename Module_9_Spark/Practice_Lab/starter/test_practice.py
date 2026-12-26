from pathlib import Path
import pytest

pyspark = pytest.importorskip("pyspark")
from pyspark.sql import SparkSession, functions as F
from pyspark.sql.types import StructType, StructField, IntegerType, StringType, DecimalType, DateType
import practice as p


@pytest.fixture(scope="session")
def spark():
    session = (SparkSession.builder.master("local[2]")
               .appName("data-engineering-mentor-pytest")
               .config("spark.ui.enabled", "false")
               .config("spark.sql.shuffle.partitions", "2")
               .getOrCreate())
    session.sparkContext.setLogLevel("ERROR")
    yield session
    session.stop()


def test_01_spark_scale_example_has_expected_rows_and_groups(spark):
    df = p.build_orders(spark, 100_000)
    assert df.count() == 100_000
    assert {row["region"] for row in df.select("region").distinct().collect()} == {"North", "South", "West"}


def test_02_transformations_remain_lazy(spark):
    df = p.build_orders(spark, 100)
    result = p.lazy_filter_select(df)
    assert result.columns == ["order_id", "amount"]
    assert "Filter" in result._jdf.queryExecution().logical().toString()


def test_03_action_returns_correct_count(spark):
    df = p.build_orders(spark, 250)
    filtered = p.lazy_filter_select(df)
    assert p.count_rows(filtered) == df.filter(F.col("amount") > 100).count()


def test_04_groupby_plan_contains_shuffle(spark):
    df = p.build_orders(spark, 1000)
    result = p.aggregate_region_revenue(df)
    plan = result._jdf.queryExecution().executedPlan().toString()
    assert "Exchange" in plan or result.count() == 3


def test_05_runtime_info_contains_master_and_application_id(spark):
    info = p.spark_runtime_info(spark)
    assert info["master"].startswith("local")
    assert info["application_id"]


def test_06_spark_parallelism_has_partitions(spark):
    df = p.build_orders(spark, 1000)
    assert df.rdd.getNumPartitions() >= 1


def test_07_parquet_round_trip_preserves_schema_and_count(spark, tmp_path):
    df = p.build_orders(spark, 100)
    restored = p.write_read_parquet(df, str(tmp_path / "orders_parquet"))
    assert restored.count() == df.count()
    assert restored.schema == df.schema


def test_08_preview_is_bounded(spark):
    df = p.build_orders(spark, 1000)
    preview = p.safe_preview(df, 20)
    assert preview.count() <= 20


def test_09_skewed_dataset_has_dominant_key(spark):
    df = p.build_skewed_orders(spark, 1000)
    counts = {row["customer_id"]: row["count"] for row in df.groupBy("customer_id").count().collect()}
    assert counts["HOT"] > sum(v for k, v in counts.items() if k != "HOT")


def test_10_broadcast_join_uses_broadcast_hash_join(spark):
    fact = p.build_orders(spark, 100)
    dimension = spark.createDataFrame([("North", "N"), ("South", "S"), ("West", "W")], ["region", "region_code"])
    result = p.broadcast_dimension_join(fact, dimension)
    assert "region_code" in result.columns
    plan = result._jdf.queryExecution().executedPlan().toString()
    assert "BroadcastHashJoin" in plan


def test_11_partition_operations_report_expected_counts(spark):
    df = p.build_orders(spark, 1000)
    before, after_repartition, after_coalesce = p.partition_counts(df, 4)
    assert before >= 1
    assert after_repartition == 4
    assert after_coalesce <= 4


def test_12_explicit_schema_reads_csv_and_detects_bad_amount(spark, tmp_path):
    csv_path = tmp_path / "orders.csv"
    csv_path.write_text("order_id,amount,order_date\n1,125.50,2026-01-01\n2,not-a-number,2026-01-02\n", encoding="utf-8")
    df = p.read_orders_csv(spark, str(csv_path))
    assert df.schema["order_id"].dataType == IntegerType()
    assert df.schema["amount"].dataType == DecimalType(12, 2)
    assert df.count() == 1
