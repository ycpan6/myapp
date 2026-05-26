items_db: dict[int, dict] = {}
_next_id = 1


def get_all() -> list[dict]:
    return list(items_db.values())


def get_by_id(item_id: int) -> dict | None:
    return items_db.get(item_id)


def create(data: dict) -> dict:
    global _next_id
    data["id"] = _next_id
    items_db[_next_id] = data
    _next_id += 1
    return data


def update(item_id: int, data: dict) -> dict | None:
    if item_id not in items_db:
        return None
    data["id"] = item_id
    items_db[item_id] = data
    return data


def delete(item_id: int) -> bool:
    if item_id not in items_db:
        return False
    del items_db[item_id]
    return True
