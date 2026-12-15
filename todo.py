def add_todo(items, title):
    items.append(title)


def list_todos(items):
    return [f"{i + 1}. {t}" for i, t in enumerate(items)]
