#!/usr/bin/env python3
"""adhd-task-picker: pick one next task by energy level and time available."""

import argparse
import json
import os
import random
import sys
from datetime import datetime, timezone

ENERGY_ORDER = {"low": 1, "medium": 2, "high": 3}
DEFAULT_DB = "tasks.json"


def load_tasks(path):
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data if isinstance(data, list) else []


def save_tasks(path, tasks):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)


def next_id(tasks):
    return max((int(t.get("id", 0)) for t in tasks), default=0) + 1


def energy_level(task):
    return ENERGY_ORDER.get(str(task.get("energy", "medium")).lower(), 2)


def eligible(tasks, energy, minutes):
    level = ENERGY_ORDER[energy]
    return [
        t
        for t in tasks
        if not t.get("done")
        and energy_level(t) <= level
        and int(t.get("minutes", 0)) <= minutes
    ]


def cmd_add(args, tasks):
    energy = str(args.energy).lower()
    if energy not in ENERGY_ORDER:
        sys.exit(f"invalid energy: {args.energy} (use low/medium/high)")
    task = {
        "id": next_id(tasks),
        "title": args.title,
        "energy": energy,
        "minutes": int(args.minutes),
        "category": args.category or "",
        "done": False,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    tasks.append(task)
    save_tasks(args.db, tasks)
    print(f"added task {task['id']}: {task['title']}")


def cmd_next(args, tasks):
    energy = str(args.energy).lower()
    if energy not in ENERGY_ORDER:
        sys.exit(f"invalid energy: {args.energy} (use low/medium/high)")
    candidates = eligible(tasks, energy, int(args.minutes))
    if not candidates:
        print("no matching tasks")
        return 0
    choice = random.choice(candidates)
    print(
        f"{choice['id']}: {choice['title']}  "
        f"({choice['energy']}, {choice['minutes']} min)"
    )
    return 0


def cmd_list(args, tasks):
    for t in tasks:
        status = "x" if t.get("done") else " "
        print(
            f"[{status}] {t.get('id')}: {t.get('title')} "
            f"({t.get('energy')}, {t.get('minutes')}m)"
        )
    return 0


def cmd_done(args, tasks):
    task_id = int(args.id)
    for t in tasks:
        if t.get("id") == task_id:
            t["done"] = True
            save_tasks(args.db, tasks)
            print(f"marked {task_id} done")
            return 0
    sys.exit(f"no task with id {task_id}")


def build_parser():
    parser = argparse.ArgumentParser(
        description="Pick one next task by energy and time"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="add a task")
    p_add.add_argument("title")
    p_add.add_argument("--energy", default="medium")
    p_add.add_argument("--minutes", type=int, default=30)
    p_add.add_argument("--category", default="")
    p_add.add_argument("--db", default=DEFAULT_DB)
    p_add.set_defaults(func=cmd_add)

    p_next = sub.add_parser("next", help="pick one next task")
    p_next.add_argument("--energy", required=True)
    p_next.add_argument("--minutes", type=int, required=True)
    p_next.add_argument("--db", default=DEFAULT_DB)
    p_next.set_defaults(func=cmd_next)

    p_list = sub.add_parser("list", help="list tasks")
    p_list.add_argument("--db", default=DEFAULT_DB)
    p_list.set_defaults(func=cmd_list)

    p_done = sub.add_parser("done", help="mark a task done")
    p_done.add_argument("id")
    p_done.add_argument("--db", default=DEFAULT_DB)
    p_done.set_defaults(func=cmd_done)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    tasks = load_tasks(args.db)
    return args.func(args, tasks)


if __name__ == "__main__":
    sys.exit(main())
