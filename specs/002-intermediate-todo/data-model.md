# Data Model: Phase II

## Task Entity (Extended)

### Structure
```python
{
    "id": int,          # Unique integer, auto-incremented
    "title": str,       # Task description, non-empty
    "completed": bool,  # Completion status
    "priority": str,    # One of ["High", "Medium", "Low"]
    "tags": list[str]   # List of normalized lowercase strings
}
```

### Constraints
- `priority`: MUST be one of the three defined literals. Default: "Medium".
- `tags`: MUST be a list (can be empty).

### Migration Hint
Existing tasks from Phase I (missing these keys) should use `.get("priority", "Medium")` and `.get("tags", [])` during display/access to avoid `KeyError`.
