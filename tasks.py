"""A small command-line task list for laboratory work 1."""

import argparse
import json
from pathlib import Path


TASKS_FILE = Path(__file__).with_name("tasks.json")


def main():
    parser = argparse.ArgumentParser(description="Manage a local task list.")
    commands = parser.add_subparsers(dest="command", required=True)
    add_command = commands.add_parser("add", help="Add a task")
    add_command.add_argument("title")
    commands.add_parser("list", help="Show all tasks")
    args = parser.parse_args()

    if args.command == "add" and not args.title.strip():
        parser.error("The task title must not be empty.")

    tasks = json.loads(TASKS_FILE.read_text(encoding="utf-8")) if TASKS_FILE.exists() else []
    if args.command == "add":
        title = args.title.strip()
        tasks.append(title)
        TASKS_FILE.write_text(
            json.dumps(tasks, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        print(f"Added: {title}")
    elif tasks:
        for number, title in enumerate(tasks, start=1):
            print(f"{number}. {title}")
    else:
        print("No tasks.")


if __name__ == "__main__":
    main()
