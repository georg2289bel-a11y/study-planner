from datetime import date


def overdue_tasks(tasks: list[dict], today: date) -> list[dict]:
    """Вернуть открытые задания, срок которых уже прошёл."""
    return [
        task for task in tasks
        if not task["done"] and date.fromisoformat(task["due_date"]) < today
    ]
