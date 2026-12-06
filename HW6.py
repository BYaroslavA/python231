import json
import os
from datetime import datetime

LOG_FILE = "runs.json"


def load_history(file_path: str) -> list[dict]:
    if not os.path.exists(file_path):
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            items = json.load(f)
            if isinstance(items, list):
                return items
            return []
    except (OSError, json.JSONDecodeError):
        return []


def save_history(file_path: str, history_list: list[dict]) -> bool:
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(history_list, f, indent=4, ensure_ascii=False)
        return True
    except OSError:
        return False


def main():
    history_list = load_history(LOG_FILE)

    time_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    run_item = {
        "id": len(history_list) + 1,
        "timestamp": time_str
    }
    history_list.append(run_item)

    save_history(LOG_FILE, history_list)

    for entry in history_list:
        print(f"Запуск #{entry['id']}: {entry['timestamp']}")


if __name__ == "__main__":
    main()
