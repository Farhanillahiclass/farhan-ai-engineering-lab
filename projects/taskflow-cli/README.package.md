# TaskFlow CLI — Command-Line Task Manager

TaskFlow CLI is a lightweight, menu-driven task manager built with Python's standard library. It demonstrates task validation, object-oriented design, JSON persistence, custom exceptions, and command-line interaction.

## Features

- Create tasks with titles, optional descriptions, priorities, and due dates.
- Validate required fields and ISO-format dates (`YYYY-MM-DD`).
- Search tasks by text.
- Filter by priority, completion status, and overdue status.
- Sort tasks using supported fields and sort directions.
- Update, complete, and delete task records.
- Display a summary of task counts and status.
- Store task data in JSON.

## Requirements

- Python 3.9 or newer is stated in the source project documentation.
- No third-party runtime packages are required.

## Setup

Extract the ZIP archive and open a terminal in the `taskflow-cli` folder.

Confirm Python is available:

```bash
python --version
```

No dependency installation is required for the standard-library application.

## Run the application

```bash
python run.py
```

The program opens an interactive menu. Follow the prompts to add, view, search, filter, sort, update, complete, or delete tasks.

## Run the tests

The project includes a `unittest` suite:

```bash
python -m unittest discover -s tests -v
```

A local test run previously reported **10 tests passed**. Run the command above in your environment to verify the current checkout.

## Project structure

```text
taskflow-cli/
├── run.py
├── src/
│   └── taskflow/
│       ├── main.py
│       ├── task.py
│       ├── task_manager.py
│       ├── storage.py
│       └── exceptions.py
├── data/
│   └── tasks.json
├── tests/
│   └── test_task_manager.py
├── screenshots/
├── report.md
└── LICENSE
```

## Screenshots

The package includes CLI and test-run screenshots:

- `screenshots/01_menu_and_add_task.png`
- `screenshots/02_view_and_sort.png`
- `screenshots/03_summary_report.png`
- [Unit test run](screenshots/04_unit_tests%20-%20Copy.png)

## Limitations

- Designed for local, single-user command-line use.
- JSON storage does not provide database-level concurrent-write coordination or remote backup.
- Due dates are handled at date granularity rather than as precise scheduled timestamps.
- This is a small learning/project tool, not a hosted enterprise task-management service.

## License

See the included `LICENSE` file.
