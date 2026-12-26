from pathlib import Path
import re
import pytest

ROOT = Path(__file__).resolve().parent
ANSWERS = ROOT / "module_1_answers.md"

TOPICS = {
    1: ["oltp", "transaction", "операц"],
    2: ["olap", "warehouse", "аналіт"],
    3: ["json", "api"],
    4: ["parquet", "колон"],
    5: ["batch", "пакет"],
    6: ["stream", "поток"],
    7: ["etl", "transform", "трансформ"],
    8: ["elt", "load", "завантаж"],
    9: ["лог", "monitor", "контрол", "retry", "перевір"],
    10: ["raw", "незмін", "оригін"],
    11: ["data engineer", "pipeline", "конве"],
    12: ["reconcil", "звір", "data quality", "якість"],
}


def sections():
    assert ANSWERS.exists(), "Створи starter/module_1_answers.md."
    text = ANSWERS.read_text(encoding="utf-8").lower()
    found = {}
    for match in re.finditer(r"^#{2,3}\s*(?:task\s*)?(\d{1,2})[.:\- ]+([^\n]+)", text, re.M):
        number = int(match.group(1))
        end = text.find("\n##", match.end())
        found[number] = text[match.end(): end if end >= 0 else len(text)]
    return text, found


@pytest.mark.parametrize("task_number", range(1, 13))
def test_each_case_has_a_written_analysis(task_number):
    _, items = sections()
    assert task_number in items, f"Додай окремий заголовок для завдання {task_number:02d}."
    body = items[task_number]
    required = ["джерел", "формат", "систем", "оброб", "споживач", "поток"]
    missing = [word for word in required if word not in body]
    assert not missing, f"У завданні {task_number:02d} бракує опису: {', '.join(missing)}."


@pytest.mark.parametrize("task_number", range(1, 13))
def test_each_case_mentions_its_core_concept(task_number):
    _, items = sections()
    assert task_number in items, f"Немає відповіді для завдання {task_number:02d}."
    body = items[task_number]
    assert any(term in body for term in TOPICS[task_number]), (
        f"У відповіді {task_number:02d} не знайдено ключової теми кейсу. "
        "Перевір, чи пояснив відповідне технічне рішення."
    )


def test_data_flow_diagram_is_present():
    text, _ = sections()
    assert "mermaid" in text or "-->" in text or "→" in text, (
        "Додай схему потоку даних у Markdown (Mermaid або послідовність блоків зі стрілками)."
    )
