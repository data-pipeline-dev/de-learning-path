from pathlib import Path
import shutil
import subprocess
import yaml
import pytest

ROOT = Path(__file__).resolve().parent


def load_compose():
    path = ROOT / "compose.yaml"
    assert path.exists(), "Створи starter/compose.yaml згідно з умовами практикуму."
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def service_networks(service):
    networks = service.get("networks", {})
    return set(networks if isinstance(networks, list) else networks.keys())


def test_02_postgres_uses_named_volume():
    compose = load_compose()
    db = compose["services"]["db"]
    assert "postgres_data" in compose.get("volumes", {})
    mounts = db.get("volumes", [])
    assert any((m.get("source") if isinstance(m, dict) else str(m).split(":")[0]) == "postgres_data" for m in mounts)


def test_03_app_uses_compose_service_dns():
    compose = load_compose()
    app = compose["services"]["app"]
    env = app.get("environment", {})
    if isinstance(env, list):
        env = dict(item.split("=", 1) for item in env if "=" in item)
    assert env.get("DB_HOST") == "db" or env.get("POSTGRES_HOST") == "db"


def test_04_dockerfile_caches_dependencies_before_source_copy():
    path = ROOT / "Dockerfile"
    assert path.exists(), "Не знайдено Dockerfile."
    lines = [line.strip().lower() for line in path.read_text(encoding="utf-8").splitlines()]
    requirements_copy = next((i for i, line in enumerate(lines) if line.startswith("copy") and "requirements" in line), None)
    install = next((i for i, line in enumerate(lines) if line.startswith("run") and "pip install" in line), None)
    source_copy = next((i for i, line in enumerate(lines) if line.startswith("copy") and line not in lines[requirements_copy:requirements_copy+1] and "." in line), None)
    assert requirements_copy is not None and install is not None and source_copy is not None
    assert requirements_copy < install < source_copy


def test_05_env_is_gitignored_and_not_committed():
    path = ROOT / ".gitignore"
    assert path.exists(), "Створи .gitignore."
    patterns = path.read_text(encoding="utf-8").splitlines()
    assert any(line.strip() in {".env", ".env.*"} for line in patterns)
    git = shutil.which("git")
    if git:
        result = subprocess.run(["git", "check-ignore", ".env"], cwd=ROOT, capture_output=True, text=True)
        assert result.returncode == 0, ".env не ігнорується Git."


def test_06_dockerignore_excludes_local_and_secret_files():
    path = ROOT / ".dockerignore"
    assert path.exists(), "Створи .dockerignore."
    text = path.read_text(encoding="utf-8")
    for pattern in [".git", ".venv", "__pycache__", ".env"]:
        assert pattern in text


def test_07_app_waits_for_healthy_database():
    compose = load_compose()
    db = compose["services"]["db"]
    app = compose["services"]["app"]
    assert db.get("healthcheck"), "Для db потрібен healthcheck."
    health_text = str(db["healthcheck"]).lower()
    assert "pg_isready" in health_text
    depends = app.get("depends_on", {})
    assert isinstance(depends, dict) and depends.get("db", {}).get("condition") == "service_healthy"


def test_08_postgres_volume_is_named_and_not_anonymous():
    compose = load_compose()
    assert "postgres_data" in compose.get("volumes", {})
    mounts = compose["services"]["db"].get("volumes", [])
    assert any("postgres_data" in str(mount) for mount in mounts)


def test_09_postgres_port_is_published_as_5433():
    compose = load_compose()
    ports = compose["services"]["db"].get("ports", [])
    normalized = [str(port) for port in ports]
    assert any(port.startswith("5433:5432") or port.startswith("127.0.0.1:5433:5432") for port in normalized)


def test_10_compose_has_app_and_db_services():
    compose = load_compose()
    assert {"app", "db"} <= set(compose.get("services", {}))


def test_11_app_and_db_share_a_user_defined_network():
    compose = load_compose()
    app_networks = service_networks(compose["services"]["app"])
    db_networks = service_networks(compose["services"]["db"])
    assert app_networks and db_networks and app_networks.intersection(db_networks)
    assert compose.get("networks"), "Оголоси user-defined network у compose.yaml."


def test_12_compose_configuration_is_valid():
    docker = shutil.which("docker")
    if not docker:
        pytest.skip("Docker CLI не встановлено; перевірка YAML-конфігурації виконана іншими тестами.")
    result = subprocess.run(
        [docker, "compose", "-f", str(ROOT / "compose.yaml"), "config", "--quiet"],
        cwd=ROOT, capture_output=True, text=True
    )
    assert result.returncode == 0, result.stderr or result.stdout
