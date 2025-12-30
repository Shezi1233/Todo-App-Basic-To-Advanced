# Feature Specification: Phase II Todo App (Organization & Usability)

**Feature Branch**: `002-intermediate-todo`
**Created**: 2025-12-30
**Status**: Draft
**Input**: Project Phase II description

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Categorize Tasks (Priority: P1)

As a user, I want to assign priorities and tags to my tasks so I can group related work and focus on what's important.

**Why this priority**: Core organization feature. Enables all filtering/sorting logic.

**Independent Test**: Assign "High" priority and "work" tag to a task, then view the list to see them displayed.

**Acceptance Scenarios**:

1. **Given** a task at index 1, **When** I set priority to "High", **Then** the task's priority field is updated to "High".
2. **Given** a task at index 1, **When** I enter tags "work, urgent", **Then** the task stores `["work", "urgent"]`.

---

### User Story 2 - Discoverability (Priority: P2)

As a user with many tasks, I want to search and filter my list so I can quickly find specific items.

**Why this priority**: High value for usability once the list grows.

**Independent Test**: Search for a keyword present in only some tasks and verify only those match.

**Acceptance Scenarios**:

1. **Given** tasks "Buy milk" and "Fix bugs", **When** I search for "bug", **Then** only "Fix bugs" is displayed.
2. **Given** tasks with different priorities, **When** I filter by "High", **Then** only High priority tasks appear.

---

### User Story 3 - Structured Views (Priority: P3)

As a user, I want to sort my pending tasks by priority or name so I can decide what to work on next.

**Why this priority**: Final polish for task management.

**Independent Test**: Choose sort by priority and verify High tasks appear before Medium/Low in the temporary view.

**Acceptance Scenarios**:

1. **Given** a list of tasks, **When** I sort by priority, **Then** I see them ordered High -> Medium -> Low without changing the underlying storage order.

### Edge Cases

- **Missing Fields**: Existing tasks from Phase I MUST have default priority "Medium" and empty tags list handled gracefully.
- **Empty Tags**: Entering only commas or empty string for tags MUST clear the tags list.
- **No Search Results**: If no tasks match a search/filter, a friendly "No tasks found" message MUST be shown.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST expand task dictionary with `priority` (str) and `tags` (list of str).
- **FR-002**: `priority` MUST default to "Medium" for new tasks.
- **FR-003**: System MUST provide a sub-menu for Filtering (Status, Priority, Tag).
- **FR-004**: System MUST provide a sub-menu for Sorting (Priority, Alphabetical, Status).
- **FR-005**: All text output MUST be in Standard English.
- **FR-006**: Sorting MUST provide a temporary view only; the original index order MUST be preserved.
- **FR-007**: Interaction MUST continue using 1-based indexing for task selection.

### Key Entities

- **Task (Enhanced)**:
  - `priority`: One of ["High", "Medium", "Low"].
  - `tags`: List of strings, normalized to lowercase.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Search/Filter operations complete in < 1 second for a list of 100 tasks.
- **SC-002**: 100% of user-facing text is in Standard English (validated against word list).
- **SC-003**: Sorting by priority correctly groups High, then Medium, then Low tasks in all edge cases.
- **SC-004**: System remains single-file and under 400 lines (relaxed from Phase I's 200).
