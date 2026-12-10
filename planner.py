from argparse import ArgumentParser
from datetime import date
import json
from pathlib import Path


def load_tasks(path: Path) -> list[dict]:
    """Загрузить задания из файла и отсортировать их по сроку."""
    with path.open(encoding="utf-8") as file:
        tasks = json.load(file)
    return sorted(tasks, key=lambda task: date.fromisoformat(task["due_date"]))


def main() -> None:
    parser = ArgumentParser(description="Список учебных заданий")
    parser.add_argument("file", nargs="?", type=Path,
                        default=Path(__file__).with_name("sample_tasks.json"))
    args = parser.parse_args()
    for task in load_tasks(args.file):
        status = "Готово" if task["done"] else "Открыто"
        print(f'{task["due_date"]} | {task["subject"]} | {task["title"]} | {status}')


if __name__ == "__main__":
    main()
