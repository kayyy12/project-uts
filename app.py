# todo-cli simple app
import sys
import json
from pathlib import Path

DB = Path.home() / ".todo_cli.json"

def load():
    if not DB.exists():
        return []
    try:
        return json.loads(DB.read_text())
    except Exception:
        return []

def save(tasks):
    DB.write_text(json.dumps(tasks, indent=2))

def list_tasks():
    tasks = load()
    if not tasks:
        print("Tidak ada tugas.")
        return
    for i, t in enumerate(tasks, 1):
        print(f"{i}. {t}")

def add_task(text):
    tasks = load()
    tasks.append(text)
    save(tasks)
    print("Tugas ditambahkan.")

def help_msg():
    print("Usage:")
    print("  python app.py list")
    print("  python app.py add <task text>")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        help_msg()
    elif sys.argv[1] == "list":
        list_tasks()
    elif sys.argv[1] == "add" and len(sys.argv) > 2:
        add_task(" ".join(sys.argv[2:]))
    else:
        help_msg()
