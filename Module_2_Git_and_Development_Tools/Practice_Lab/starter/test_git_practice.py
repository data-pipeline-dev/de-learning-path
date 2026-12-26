from pathlib import Path
import subprocess
import pytest

ROOT = Path(__file__).resolve().parent
REPO = ROOT / "git-practice"
NOTES = ROOT / "git-practice-notes.md"


def git(*args, check=True):
    result = subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True)
    if check:
        assert result.returncode == 0, result.stderr or result.stdout
    return result


def test_01_local_repository_initialized():
    assert (REPO / ".git").exists(), "Ініціалізуй локальний репозиторій starter/git-practice."


def test_02_commit_history_exists():
    count = int(git("rev-list", "--count", "HEAD").stdout.strip())
    assert count >= 2, "Створи щонайменше два осмислені commits."


def test_03_main_branch_is_checked_out():
    assert git("branch", "--show-current").stdout.strip() == "main"


def test_04_feature_branches_exist():
    branches = git("branch", "--list").stdout
    assert "feature/customer-report" in branches
    assert "feature/report" in branches


def test_05_origin_remote_is_configured():
    remotes = git("remote").stdout.splitlines()
    assert "origin" in remotes
    assert git("remote", "get-url", "origin").stdout.strip()


def test_06_gitignore_excludes_virtual_environment():
    path = REPO / ".gitignore"
    assert path.exists()
    text = path.read_text(encoding="utf-8")
    assert ".venv" in text or "venv/" in text


def test_07_requirements_file_tracks_project_dependencies():
    path = REPO / "requirements.txt"
    assert path.exists()
    text = path.read_text(encoding="utf-8").lower()
    assert "pandas" in text and "requests" in text


def test_08_notes_document_all_practice_steps():
    assert NOTES.exists(), "Створи git-practice-notes.md поруч із папкою git-practice."
    text = NOTES.read_text(encoding="utf-8").lower()
    for task in range(1, 21):
        assert (f"{task:02d}" in text or f"завдання {task}" in text or f"## {task}." in text), f"Не задокументовано завдання {task}."


def test_09_feature_report_is_merged_into_main():
    result = git("merge-base", "--is-ancestor", "feature/report", "main", check=False)
    assert result.returncode == 0, "Зміни feature/report мають бути включені в main."


def test_10_working_tree_has_no_unmerged_conflicts():
    output = git("status", "--porcelain").stdout
    assert not any(line.startswith(("UU ", "AA ", "DD ", "AU ", "UA ", "DU ", "UD ")) for line in output.splitlines())


def test_11_revert_was_recorded_as_a_new_commit():
    log = git("log", "--oneline", "--all").stdout.lower()
    assert "revert" in log, "Для опублікованої зміни створи окремий revert commit."


def test_12_stash_is_not_left_unapplied():
    stash = git("stash", "list").stdout.strip()
    assert not stash, "Після вправи віднови або видали тимчасово відкладені зміни."
