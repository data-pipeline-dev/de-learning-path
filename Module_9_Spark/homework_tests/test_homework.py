from pathlib import Path
import csv
import json

ROOT=Path(__file__).resolve().parents[1]
SUB=ROOT/"homework"

def read(folder,name):
    p=SUB/folder/name
    assert p.exists(),f"Не знайдено {p.relative_to(ROOT)}"
    s=p.read_text(encoding="utf-8").strip()
    assert s,f"{name} порожній"
    return s

def rows(folder,name):
    p=SUB/folder/name
    assert p.exists(),f"Не знайдено {p.relative_to(ROOT)}"
    with p.open(encoding="utf-8-sig",newline="") as f: return list(csv.DictReader(f))

def test_9_1_big_data_assessment():
    s=read("lesson_9_1","big_data_assessment.md").lower()
    for term in ("volume","velocity","variety","veracity","value","20 mb","500 gb","streaming"):
        assert term in s,f"Оціни {term}"
    assert "spark" in s and ("scale" in s or "масштаб" in s)

def test_9_2_spark_session_result():
    d=json.loads(read("lesson_9_2","spark_result.json"))
    assert d["row_count"]==3 and d["amount_sum"]==600
    assert "id" in d["columns"] and "amount" in d["columns"]
    assert d["spark_version"]

def test_9_3_spark_architecture():
    s=read("lesson_9_3","spark_architecture.md").lower()
    for term in ("driver","executor","cluster manager","partition","task","job","shuffle","write"):
        assert term in s,f"Архітектура має містити {term}"

def test_9_4_dataframe_aggregation():
    out=rows("lesson_9_4","customer_summary.csv")
    got={r["customer_id"]:(int(r["order_count"]),int(r["total_amount"])) for r in out}
    assert got=={"C01":(1,150),"C02":(1,250),"C03":(2,700)}
    d=json.loads(read("lesson_9_4","run_report.json"))
    assert d["filtered_rows"]==4 and d["total_amount"]==1100

def test_9_5_spark_sql_matches_dataframe_result():
    out=rows("lesson_9_5","spark_sql_summary.csv")
    got={r["customer_id"]:(int(r["order_count"]),int(r["total_amount"])) for r in out}
    assert got=={"C01":(1,150),"C02":(1,250),"C03":(2,700)}
    s=read("lesson_9_5","comparison.md").lower()
    assert "dataframe" in s and "spark sql" in s

def test_9_6_partitioned_parquet_roundtrip():
    d=json.loads(read("lesson_9_6","parquet_validation.json"))
    assert d["input_rows"]==8 and d["output_rows"]==8
    assert d["input_amount_sum"]==1800 and d["output_amount_sum"]==1800
    path=SUB/"lesson_9_6"/"parquet_output"
    assert path.exists() and any(path.rglob("*.parquet")), "Не знайдено Parquet-файлів"
    for month in ("2026-01","2026-02","2026-03"):
        assert any(month in str(p) for p in path.rglob("*.parquet")),f"Немає partition {month}"

def test_9_7_transformations_and_actions_classified():
    s=read("lesson_9_7","operation_classification.md").lower()
    for term in ("read","filter","select","groupby","write","transformation","action","shuffle","narrow","wide"):
        assert term in s,f"Поясни {term}"

def test_9_8_cache_comparison_control_totals():
    d=json.loads(read("lesson_9_8","cache_results.json"))
    assert d["customer_totals"]=={"C01":450,"C02":650,"C03":700}
    assert d["month_totals"]=={"2026-01":500,"2026-02":750,"2026-03":550}
    assert d["total_amount"]==1800
    s=read("lesson_9_8","explain_comparison.txt").lower()
    assert "exchange" in s and "inmemorytablescan" in s and "unpersist" in s
