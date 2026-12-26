import pandas as pd

import src.pipeline as pipeline


def test_transform_expected_counts(tmp_path, monkeypatch):
    orders = pd.DataFrame({
        "order_id": ["1001", "1002", "1003", "1004", "1005", "1006", "1007", "1008"],
        "customer_id": ["C01", "C02", "C01", "C03", "C02", "C04", "C03", "C01"],
        "amount": ["300", "850", "360", "1500", "bad", "800", "-430", "180"],
        "status": ["paid", "paid", "pending", "paid", "paid", "paid", "paid", "pending"],
        "created_at": [
            "2026-01-01 10:00:00", "2026-01-02 11:00:00",
            "2026-01-03 12:00:00", "2026-01-04 13:00:00",
            "2026-01-05 14:00:00", "2026-01-06 15:00:00",
            "2026-01-07 16:00:00", "2026-01-08 17:00:00"
        ],
    })
    customers = pd.DataFrame({
        "customer_id": ["C01", "C02", "C03", "C04"],
        "customer_name": ["Anna", "Oleh", "Iryna", "Marko"],
        "city": ["Kyiv", "Lviv", "Odesa", "Dnipro"],
    })
    orders.to_csv(tmp_path / "orders.csv", index=False)
    customers.to_csv(tmp_path / "customers.csv", index=False)

    monkeypatch.setattr(pipeline, "DATA_ROOT", tmp_path)
    monkeypatch.setattr(pipeline, "STARTER", tmp_path)
    extracted = pipeline.extract("test_run")
    transformed = pipeline.transform(extracted)

    assert transformed["received"] == 8
    assert transformed["accepted"] == 6
    assert transformed["rejected"] == 2
    assert transformed["accepted_amount"] == 3990.00
