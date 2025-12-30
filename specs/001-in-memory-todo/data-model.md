# Data Model: Phase I

## Task Entity

### Structure
```python
{
    "id": int,          # Unique integer, auto-incremented
    "title": str,       # Task description, non-empty
    "completed": bool   # Completion status (default: False)
}
```

### Constraints
- `id`: Non-zero, positive.
- `title`: 1-255 characters (typical practical limit), leading/trailing whitespace removed.
- `completed`: Boolean only.

### Storage
Memory-only `tasks` list.
```python
tasks = []
id_counter = 1
```
