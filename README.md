# ADHD Task Picker

A tiny, local-first Python CLI that picks **one** next task from your list based on
your energy level and how much time you have. Built for low-energy and ADHD days
when a long todo list leads to staring at it and doing nothing.

No accounts, no cloud, no subscriptions. Your tasks live in a plain JSON file on
your computer. You make one choice — energy and minutes — and the CLI prints
exactly one task to start.

Made by **Asdale Dynamics, LLC** (Indiana) — beginner-friendly AI education,
books, and practical tools. Explained plain English, step by step, never
condescending. dylanasdale.github.io

## Who this is for

Anyone who keeps a todo list but freezes when choosing what to do next —
especially on low-energy or ADHD days. If you've ever scrolled past a 30-item
list and accomplished nothing, this is for you.

## Usage

```bash
# Make the script executable (optional)
chmod +x picker.py

# Add a task
python picker.py add "Reply to email" --energy low --minutes 10

# Add a few more tasks
python picker.py add "Draft chapter outline" --energy medium --minutes 45
python picker.py add "Laundry" --energy low --minutes 15

# See all your tasks
python picker.py list

# Pick one next task: low energy, 20 minutes available
python picker.py next --energy low --minutes 20

# Pick one next task: high energy, one hour available
python picker.py next --energy high --minutes 60

# Mark a task done
python picker.py done 1

# Use a different storage file
python picker.py add "Buy groceries" --energy medium --minutes 30 --db mytasks.json
python picker.py next --energy medium --minutes 30 --db mytasks.json
```

Energy levels: `low`, `medium`, `high`. A task shows up when its energy is at or
below yours and it fits within your available minutes. Done tasks are skipped.

## Tests

```bash
python -m unittest discover
# or
python -m pytest
```

All tests run offline with no network or secrets required.

## License

MIT. Copyright (c) 2026 Asdale Dynamics, LLC. Credit to Asdale Dynamics, LLC.
