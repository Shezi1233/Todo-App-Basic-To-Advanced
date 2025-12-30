# Research: Phase II Todo App

## Decision: Priority Sorting
**Decision**: Use a custom mapping dictionary `{'High': 0, 'Medium': 1, 'Low': 2}` for sorting.
**Rationale**: Allows for simple numeric comparison while maintaining human-readable string labels in the data model.
**Alternatives Considered**:
- Storing priority as 1, 2, 3 in task: Rejected as it makes display/debugging less intuitive.

## Decision: Tag Normalization
**Decision**: Normalize tags to lowercase on entry.
**Rationale**: Consistency in searching/filtering. "Work" and "work" should be treated as the same tag to avoid user confusion.

## Decision: Temporary Views for Search/Filter/Sort
**Decision**: Return a new filtered/sorted list for display without modifying the `tasks` global list.
**Rationale**: Preserves the 1-based indexing relationship to the original task list for update/delete operations while providing flexible views.
