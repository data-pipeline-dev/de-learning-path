"""Домашнє завдання 5.1 — Робота з файлами та директоріями."""

import csv
import json
from pathlib import Path


def main():
    # TODO 1: Побудуй шляхи до data/input та data/output
    # відносно розташування цього файлу за допомогою pathlib.

    # TODO 2: Прочитай pipeline_config.json через json.load().
    # Отримай source_file, target_file та required_status.

    # TODO 3: Прочитай вхідний CSV через csv.DictReader.
    # Залиш рядки з потрібним статусом і порахуй суму amount.

    # TODO 4: Створи папку для результату та запиши рядки
    # у вихідний CSV через csv.DictWriter.

    # TODO 5: Виведи кількість записаних рядків і загальну суму.
    # Формат повідомлень:
    # Rows written: 5
    # Total amount: 3880.00
    pass


if __name__ == "__main__":
    main()
