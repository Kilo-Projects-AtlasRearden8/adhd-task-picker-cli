# STATUS

## What was built

`adhd-task-picker-cli` — a tiny local-first Python CLI that picks **one** next task
from a todo list based on your energy level and time available, for low-energy and
ADHD days when a long list leads to staring and doing nothing.

Files:
- `picker.py` — CLI: `add`, `next`, `list`, `done`. Tasks stored in local JSON
  (default `tasks.json`, `--db` to override).
- `tests/test_picker.py` — 10 unit tests for selection logic (energy filtering,
  minutes filtering, done-task exclusion, ID generation, JSON round-trip).
- `README.md` — Usage section with copy-paste commands, credits Asdale Dynamics, LLC.
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC.
- `idea.md` — quality-gate problem statement with VERDICT: BUILD.
- `STATUS.md` — this file.

## How to run

```bash
python picker.py add "Reply to email" --energy low --minutes 10
python picker.py add "Draft chapter outline" --energy medium --minutes 45
python picker.py next --energy low --minutes 20
python picker.py list
python picker.py done 1
```

## Verification results

- `python -m unittest discover`: 10 tests, OK
- `python -m pytest`: 10 passed
- CLI smoke test: add/list/next/done all work; `next --energy low --minutes 20`
  returned `3: Laundry (low, 15 min)`; `done 1` marked the task complete.

## Known gaps

- Selection is random among eligible tasks (intentional: removes decision fatigue),
  so there is no priority ordering within a band.
- No editing or deleting of tasks beyond marking done.
- Single-user local file; no sync or cloud.
- `tasks.json` is gitignored (user data).
