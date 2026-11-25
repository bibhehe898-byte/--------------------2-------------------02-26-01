"""Интеграционные тесты CLI через subprocess."""
import subprocess
import sys
from pathlib import Path
import pytest

ROOT = Path(__file__).parent.parent
MAIN = ROOT / "main.py"


def run_cli(*args: str) -> subprocess.CompletedProcess:
    """Запустить main.py с аргументами и вернуть результат."""
    return subprocess.run(
        [sys.executable, str(MAIN), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        cwd=ROOT,
    )


class TestCLI:
    def test_help(self):
        r = run_cli("--help")
        assert r.returncode == 0
        assert "Алгоритмическая обработка" in r.stdout

    def test_default_run(self):
        r = run_cli()
        assert r.returncode == 0
        assert "Источник данных" in r.stdout

    def test_kind_sine(self):
        r = run_cli("--kind", "sine", "--n", "10", "--window", "3")
        assert r.returncode == 0
        assert "sine" in r.stdout

    def test_invalid_kind_fails(self):
        r = run_cli("--kind", "invalid")
        assert r.returncode != 0  # argparse завершится с ошибкой

    def test_bad_window_fails(self):
        r = run_cli("--n", "3", "--window", "10")
        assert r.returncode == 1
        assert "Ошибка анализа" in r.stderr

    def test_save_and_load_roundtrip(self, tmp_path):
        file_path = tmp_path / "series.json"
        # Сохраняем
        r1 = run_cli("--kind", "random", "--n", "10", "--save", str(file_path))
        assert r1.returncode == 0
        assert file_path.exists()
        # Загружаем
        r2 = run_cli("--load", str(file_path), "--window", "3")
        assert r2.returncode == 0
        assert "файл" in r2.stdout