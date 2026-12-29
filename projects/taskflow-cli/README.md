<p align="center"><a href="./taskflow-cli.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-2563EB?style=for-the-badge" alt="Download TaskFlow CLI project ZIP"></a> <a href="../README.md"><img src="https://img.shields.io/badge/←-All%20Projects-334155?style=for-the-badge" alt="All projects"></a></p>

<p align="center"><img src="./portfolio-visuals/hero.svg" alt="TaskFlow CLI — Task Management Console isometric project banner" width="100%"></p>

# TaskFlow CLI — Enterprise Task Management Console

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Python Version](https://img.shields.io/badge/Python-3.9%2B-brightgreen.svg)
![Build Status](https://img.shields.io/badge/Tests-10%20Passed-success.svg)

**TaskFlow CLI** is a modular, menu-driven command-line task management suite built in pure standard Python. Developed as part of the **Learn Depth Machine Learning Internship — Track 1 (Level-4 Python Project Challenge: Project #8)**.

The project demonstrates clean software architecture, object-oriented design patterns, persistent JSON storage with atomic writes, custom exception management, and strict input validation.

---

## Technical Highlights & Architecture

- **Clean Layered Architecture:** Clear separation of concerns between data models (`task.py`), persistence handling (`storage.py`), business logic (`task_manager.py`), and UI presentation (`main.py`).
- **Atomic JSON Persistence:** Safe multi-transaction handling preventing file corruption during hardware or process interrupts.
- **Custom Exception Handling:** Hierarchical exception structure isolating standard Python errors from domain logic failures.
- **Dynamic Overdue Engine:** Real-time state computation evaluating task deadlines against system clock without manual intervention.
- **Zero External Dependencies:** Native standard library implementation reducing dependency-management overhead. Platform behaviour can still vary, and standard-library code still requires normal security review.

---

## Features Summary

- **Task Creation & Validation:** Add tasks with auto-formatted IDs, priority levels (`Low`, `Medium`, `High`), optional descriptions, and dynamic ISO date verification (`YYYY-MM-DD`).
- **Advanced Query Engine:** Search by title/description keywords, filter by priority or completion state, and query overdue items dynamically.
- **Flexible Sorting:** Sort dataset by priority hierarchy, due date, status, title, or system ID in ascending/descending orders.
- **Atomic CRUD Operations:** Complete task updating, status toggling, and permanent record deletion.
- **Executive Status Summary:** Integrated analytics engine displaying aggregated counts, pending metrics, and overdue task ratios.
- **Resilient File Parsing:** Fault-tolerant storage parser that safely flags and isolates corrupted individual JSON entries without crashing the application state.

---

## Repository Structure

```text
taskflow-cli/
├── run.py                       # Application Entry Launcher
├── src/
│   └── taskflow/
│       ├── __init__.py          # Package initialization
│       ├── main.py              # CLI Interface & Navigation Manager
│       ├── task.py              # Core Task Domain Model & Serialization
│       ├── task_manager.py      # Business Logic, Filter/Sort & Aggregations
│       ├── storage.py           # Atomic JSON Storage Layer
│       └── exceptions.py        # Domain Custom Exception Hierarchy
├── data/
│   └── tasks.json               # Auto-initialized JSON Database
├── tests/
│   └── test_task_manager.py     # Unit Testing Suite (10 Test Cases)
├── screenshots/                 # Demonstration & Execution Screenshots
├── LICENSE                      # MIT Open Source License
├── README.md                    # Project Documentation
└── report.md                    # In-depth Technical Architecture Report
```

---

## Installation & Setup

### Prerequisites
- Python 3.9 or higher

### Environment Setup
1. Open the project folder in your terminal or editor.

2. Confirm Python availability:
   ```bash
   python3 --version
   ```
   *(No additional package installation required — zero cost and zero dependency setup).*

---

## Running the Application

Execute the entry launcher from the root folder:

```bash
python3 run.py
```

### Interactive CLI Walkthrough

```text
==================================================
              TASKFLOW CLI MANAGER
==================================================
1. Add Task
2. View All Tasks
3. Search Tasks
4. Filter Tasks
5. Sort Tasks
6. Update Task
7. Mark Task Complete
8. Delete Task
9. View Executive Summary
0. Exit
==================================================
Select an option: 1

Title: Implement Cross-Validation Pipeline
Description: Complete 5-fold CV for model evaluation
Priority [Low/Medium/High] (default Medium): High
Due date YYYY-MM-DD (optional): 2026-08-25

[SUCCESS] Task added: [001] Implement Cross-Validation Pipeline | Priority: High | Status: Pending | Due: 2026-08-25
```

---

## Testing & Quality Assurance

The application features a comprehensive unit testing suite using Python's native `unittest` framework.

Run the test suite:
```bash
python3 -m unittest discover -s tests -v
```

### Automated Test Matrix

| ID | Test Scenario | Category | Expected Result |
| :--- | :--- | :--- | :--- |
| **TC-01** | Add Valid Task | Functional | Task initialized with auto-generated ID |
| **TC-02** | Empty Title Input | Boundary / Validation | Raises `ValidationError` |
| **TC-03** | Malformed Date Input | Validation | Rejects invalid format (`YYYY-MM-DD` enforced) |
| **TC-04** | Overdue Detection | Business Logic | Correctly flags past due dates as overdue |
| **TC-05** | Completed Overdue Task | Business Rule | Completed tasks never register as overdue |
| **TC-06** | Invalid Task ID Lookup | Exception | Raises `TaskNotFoundError` |
| **TC-07** | Duplicate Title Assignment | Edge Case | Assigns distinct unique primary keys |
| **TC-08** | Storage Persistence Reload | Data Integrity | Serializes and recovers data accurately from disk |
| **TC-09** | Priority Sorting Order | Logic | Correctly orders `High` > `Medium` > `Low` |
| **TC-10** | Delete Record | Data Modification | Removes entity permanently from dataset |

---

## Demonstration Evidence

Visual records of the operational CLI and unit test execution:

### 1. Task Creation & Input Validation
![Menu and Add Task](./screenshots/01_menu_and_add_task.png)

### 2. View All Tasks & Sorting
![View and Sort](./screenshots/02_view_and_sort.png)

### 3. Executive Analytics Dashboard
![Summary Report](./screenshots/03_summary_report.png)

### 4. Automated Unit Testing Suite
![Unit Tests](./screenshots/04_unit_tests%20-%20Copy.png)


## Limitations

- **Single-Node Execution:** Designed for single-user local CLI operations without remote concurrency locking.
- **Date Granularity:** Tracks due dates at day resolution (`YYYY-MM-DD`) without precise timestamping.

---

## Future Roadmap

- **Export Subsystem:** Export task ledgers to structured CSV and Markdown reports.
- **Relational Storage:** Optional SQLite storage adapter alongside JSON persistence.
- **Rich Terminal UI:** Enhanced styling with colored status tags and progress meters.

---

## License

Distributed under the **MIT License**. See `LICENSE` for more information.

**Author:** Muhammad Farhan  
**LinkedIn:** [https://www.linkedin.com/in/muhammadfarhanmrs](https://www.linkedin.com/in/muhammadfarhanmrs)  
**Repository:** [https://github.com/Farhanillahiclass/taskflow-cli](https://github.com/Farhanillahiclass/taskflow-cli)


## Visual overview

<p align="center"><img src="./portfolio-visuals/architecture.svg" alt="TaskFlow CLI — Task Management Console architecture" width="100%"></p>
<p align="center"><img src="./portfolio-visuals/project-cards.svg" alt="TaskFlow CLI — Task Management Console modules" width="100%"></p>


## Repository structure (verified)

```text
taskflow-cli/
├── src/taskflow/          # Domain model, manager, storage and exceptions
├── tests/                 # unittest suite
├── data/tasks.json        # Local task data
├── screenshots/           # CLI and test evidence
├── run.py                 # Application launcher
├── requirements.txt
├── report.md
├── LICENSE
└── README.md
```



## Data model, persistence and behaviour

TaskFlow CLI separates its responsibilities into a task model, storage layer, task manager, CLI interface and domain exceptions. The documented storage format is JSON, and the application uses the Python standard library rather than third-party runtime packages.

| Layer | Responsibility |
|---|---|
| Task model | Task fields, validation and serialization |
| Storage | JSON load/save and atomic-write handling |
| Task manager | Create, search, filter, sort, update, complete and delete operations |
| CLI | Menu navigation and user input/output |
| Exceptions | Domain-specific error reporting |
| Tests | unittest coverage for core business rules and persistence |

### Input and output

Users enter task titles, optional descriptions, priority values and optional ISO-format due dates. The application stores task records in its JSON data file and computes overdue state from the current system date/time when requested. The README documents a 10-case unit-test suite; run the supplied unittest command to confirm the result in the current environment.

### Limitations

This is a local single-user CLI tool, not a hosted multi-user task service. JSON storage does not provide database-level concurrent-write coordination, remote backup or account authentication. Keep the data file backed up and avoid simultaneous writes from multiple application processes.

## Support and contact


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)