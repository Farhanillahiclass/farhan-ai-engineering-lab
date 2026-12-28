# TaskFlow CLI

A modular, menu-driven Python task manager with separated domain, business-logic, persistence and CLI layers.

**Original source:** [Farhanillahiclass/taskflow-cli](https://github.com/Farhanillahiclass/taskflow-cli)  
**License:** MIT (source repository)  
**Runtime dependencies:** Python standard library  
**Source review:** Static review of README, task model, manager, JSON storage and unit tests.

## Architecture

- `task.py`: validated Task model, status/priority rules, date parsing and overdue calculation.
- `task_manager.py`: CRUD, search, filtering, sorting, summaries and persistence coordination.
- `storage.py`: JSON file persistence using temporary-file replacement.
- `main.py`: interactive terminal menu.
- `exceptions.py`: domain-specific exception types.

## Strengths

- Clean separation between data model, business logic, persistence and presentation.
- Standard-library-only runtime.
- Validation for titles, priority, status and ISO due dates.
- Unit tests use temporary files, avoiding mutation of the user's normal task data.
- Search, filters, sorting and overdue summary provide a complete small CLI use case.

## Findings to fix or clarify

1. **Clearing an optional due date:** `update_task()` filters out values equal to `None`, so a caller cannot explicitly clear an existing due date through the current update API. Add a clear-field mechanism or a sentinel to distinguish “not supplied” from “set to None”.
2. **Priority reverse sorting:** priority rank maps High to 0 and Low to 2; using `reverse=True` reverses that order. Document the intended meaning or normalize the direction.
3. **Corrupt records:** individual invalid task records are skipped during load. Consider reporting how many records were skipped so data loss is visible to the user.
4. **Persistence durability:** temporary-file replacement is useful for atomic replacement, but the implementation does not add cross-process locking or explicit fsync guarantees. Keep the README claim scoped to its actual behavior.
5. **Sample data:** keep personal or realistic task content out of the public sample JSON; use synthetic examples.

## Validation status

- [x] Source structure and core modules statically reviewed.
- [x] MIT license present in source repository.
- [ ] Run the test suite in a clean local environment.
- [ ] Verify CLI flows and edge cases, including clearing a due date and reverse priority sorting.
- [ ] Confirm sample data contains no personal information.

No runtime test is claimed by this portfolio review. The original repository remains the source of truth; no code has been copied or changed.
