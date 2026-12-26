import json
from pathlib import Path

import pandas as pd

import src.pipeline as pipeline


def test_full_transform_path(tmp_path, monkeypatch):
    starter = tmp_path / "starter"
    starter.mkdir()
    pd.DataFrame({
        "order_id": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008],
        "customer_id": ["C01", "C02", "C01", "C03", "C02", "C04", "C03", "C01"],
        "amount": ["300", "850", "360", "1500", "bad", "800", "-430", "180"],
        "status": ["paid", "paid", "pending", "paid", "paid", "paid", "paid", "pending"],
        "created_at": [
            "2026-01-01 10:00:00", "2026-01-02 11:00:00",
            "2026-01-03 12:00:00", "2026-01-04 13:00:00",
            "2026-01-05 14:00:00", "2026-01-06 15:00:00",
            "2026-01-07 16:00:00", "2026-01-08 17:00:00",
        ],
    }).to_csv(starter / "orders.csv", index=False)
    pd.DataFrame({
        "customer_id": ["C01", "C02", "C03", "C04"],
        "customer_name": ["Anna", "Oleh", "Iryna", "Marko"],
        "city": ["Kyiv", "Lviv", "Odesa", "Dnipro"],
    }).to_csv(starter / "customers.csv", index=False)

    monkeypatch.setattr(pipeline, "DATA_ROOT", tmp_path / "data")
    monkeypatch.setattr(pipeline, "STARTER", starter)

    extracted = pipeline.extract("test_run")
    extract_report = json.loads(Path(extracted["extract_report_path"]).read_text(encoding="utf-8"))
    assert extract_report["files"][0]["row_count"] == 8
    assert extract_report["files"][0]["status"] == "success"
    validated = pipeline.validate(extracted)
    transformed = pipeline.transform(validated)

    assert extracted["received"] == 8
    assert validated["accepted"] == 6
    assert validated["rejected"] == 2
    assert validated["accepted_amount"] == 3990.00
    assert transformed["transformed_rows"] == 6

    clean = pd.read_csv(transformed["processed_path"])
    rejected = pd.read_csv(transformed["rejected_path"])
    assert clean["order_id"].is_unique
    assert clean["city"].notna().all()
    assert len(rejected) == 2
    assert set(rejected["order_id"]) == {1005, 1007}
