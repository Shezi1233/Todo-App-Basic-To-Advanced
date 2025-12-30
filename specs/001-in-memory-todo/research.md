# Research: In-Memory Python Todo App

## Decision: Procedural Python Script
**Decision**: Use a single-entry `todo.py` script using functions for each CRUD operation.
**Rationale**: Aligns with "Extreme Simplicity" and "Maximum 200 lines" constraints. Classes are avoided as per user instructions.
**Alternatives Considered**:
- Multi-file package: Rejected as excessive for Phase I logic.
- Class-based model: Rejected by explicit user constraint.

## Decision: ID Tracking
**Decision**: Use a global `id_counter` variable.
**Rationale**: Simplest way to ensure "never reused" unique IDs in an in-memory session.
**Alternatives Considered**:
- Using `len(tasks) + 1`: Rejected because deleting items would cause ID collisions.

## Decision: Input Normalization
**Decision**: Always call `.strip()` on input and handle `empty` checks immediately.
**Rationale**: Prevents accidental empty tasks or whitespace-only labels.
