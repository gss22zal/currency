import json
import os
import time

CACHE_FILE = "currency_rate.json"
CACHE_DURATION_SEC = 24 * 60 * 60  # 24 часа


def save_to_file(data: dict, path: str = CACHE_FILE) -> None:
    """Сохраняет данные в JSON файл."""
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def read_from_file(path: str = CACHE_FILE) -> dict | None:
    """
    Читает данные из JSON файла.
    :return: Словарь с данными или None, если файл не найден или поврежден.
    """
    if not os.path.exists(path):
        return None
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return None


def is_cache_fresh(path: str = CACHE_FILE) -> bool:
    """Проверяет, существует ли файл и моложе ли он 24 часов."""
    if not os.path.exists(path):
        return False
    file_mtime = os.path.getmtime(path)
    return (time.time() - file_mtime) < CACHE_DURATION_SEC