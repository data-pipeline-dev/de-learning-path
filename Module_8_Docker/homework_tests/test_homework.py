from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
SUB = ROOT / "homework"

def read(folder, name):
    p=SUB/folder/name
    assert p.exists(), f"Не знайдено {p.relative_to(ROOT)}"
    s=p.read_text(encoding="utf-8").strip()
    assert s, f"{name} порожній"
    return s

def test_8_1_containerization_decision():
    s=read("lesson_8_1","decision.md").lower()
    for term in ("image","container","virtual machine","volume","reproduc"):
        assert term in s, f"Поясни {term}"

def test_8_2_docker_architecture_and_lifecycle():
    s=read("lesson_8_2","docker_architecture.md").lower()
    for term in ("cli","daemon","image","container","registry","pull","run","stop","remove","3.12-slim"):
        assert term in s, f"Не описано {term}"

def test_8_3_cli_evidence():
    s=read("lesson_8_3","command_results.txt").lower()
    for term in ("python 3.12","docker ps","docker ps -a","docker logs","de-python-check"):
        assert term in s, f"Додай результат команди {term}"

def test_8_4_dockerfile_build_context():
    dockerfile=read("lesson_8_4","Dockerfile")
    for term in ("FROM python:3.12-slim","WORKDIR /app","COPY requirements.txt","RUN pip install","COPY main.py","CMD"):
        assert term.lower() in dockerfile.lower(), f"Dockerfile має містити {term}"
    requirements=read("lesson_8_4","requirements.txt")
    assert "pandas==2.2.3" in requirements
    ignore=read("lesson_8_4",".dockerignore")
    for term in (".env",".venv","__pycache__",".git"):
        assert term in ignore
    main=read("lesson_8_4","main.py")
    assert "ETL container is ready" in main

def test_8_5_volume_persistence_evidence():
    s=read("lesson_8_5","persistence_check.md").lower()
    for term in ("pg_training_data","training_check","persisted","pg-training","etl_training_net"):
        assert term in s, f"Не підтверджено {term}"

def test_8_6_compose_is_valid_and_secrets_ignored():
    compose=read("lesson_8_6","compose.yaml").lower()
    for term in ("postgres:16","adminer:4","pg_data","training_net","healthcheck","pg_isready","service_healthy"):
        assert term in compose, f"compose.yaml має містити {term}"
    gitignore=read("lesson_8_6",".gitignore")
    assert ".env" in gitignore
    env=read("lesson_8_6",".env.example")
    assert all(k in env for k in ("POSTGRES_DB","POSTGRES_USER","POSTGRES_PASSWORD"))

def test_8_7_docker_etl_project_contract():
    project=SUB/"lesson_8_7"/"docker-etl"
    for rel in ("Dockerfile","compose.yaml","requirements.txt",".dockerignore",".gitignore","README.md","sql/init.sql","src/main.py","data/raw/orders.csv","data/raw/customers.csv"):
        assert (project/rel).exists(), f"Відсутній {rel}"
    compose=(project/"compose.yaml").read_text(encoding="utf-8").lower()
    for term in ("postgres:16","healthcheck","service_healthy","db","etl","pg_data","networks"):
        assert term in compose
    report=project/"reports"/"reconciliation.json"
    assert report.exists(), "Додай reports/reconciliation.json"
    data=json.loads(report.read_text(encoding="utf-8"))
    assert data["input_rows"]==8 and data["accepted_rows"]==6 and data["rejected_rows"]==2
    assert round(float(data["accepted_amount"]),2)==3990.00
    assert data["target_unique_orders"]==6
