# ADHD Task Picker

A tiny local-first Python CLI that picks **one** next task from your list based on your energy level and time available. Built for low-energy and ADHD days when a long todo list leads to staring and doing nothing.

No accounts, no cloud, no decisions left to make. Tasks live in a local JSON file.

Credit: built by **Asdale Dynamics, LLC** (Indiana) — beginner-friendly AI education, books, and practical tools. dylanasdale.github.io

## Usage

```bash
# Clone or open this folder, then make the CLI executable (optional)
chmod +x picker.py

# Add tasks
python picker.py add "Reply to email" --energy low --minutes 10
python picker.py add "Draft chapter outline" --energy medium --minutes 45
python picker.py add "Laundry" --energy low --minutes 15

# List your tasks
python picker.py list

# Pick one next task when you have low energy and 20 minutes
python picker.py next --energy low --minutes 20

# Pick one next task with high energy and an hour
python picker.py next --energy high --minutes 60

# Mark a task done
python picker.py done 1

# Use a custom storage file
python picker.py add "Buy groceries" --energy medium --minutes 30 --db mytasks.json
python picker.py next --energy medium --minutes 30 --db mytasks.json
```

Energy levels: `low`, `medium`, `high`. A task shows up when its energy is at or below yours and it fits within your available minutes.

## Tests

```bash
python -m unittest discover
# or
python -m pytest
```

## License

MIT. Copyright (c) 2026 Asdale Dynamics, LLC.
