# Feature Specification: In-Memory Python Console Todo App

**Feature Branch**: `001-in-memory-todo`
**Created**: 2025-12-30
**Status**: Draft
**Input**: Project Phase I description

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add & View Tasks (Priority: P1)

As a busy user, I want to add tasks to my list and see them immediately so I can track my work.

**Why this priority**: Core foundation. Without adding and viewing, the app has no purpose.

**Independent Test**: Add "Buy milk", verify user sees a confirmation with ID 1, then view list and see "1. [ ] Buy milk".

**Acceptance Scenarios**:

1. **Given** an empty list, **When** I add "Task 1", **Then** I see "Task added successfully with ID: 1".
2. **Given** a list with tasks, **When** I view the list, **Then** I see each task with its visible number, status emoji (❌/✅), and title.

---

### User Story 2 - Toggle Completion (Priority: P2)

As a user, I want to toggle tasks as completed so I can distinguish between done and pending items.

**Why this priority**: Essential for "todo" functionality.

**Independent Test**: Add a task, toggle it, and verify the emoji changes from pending to completed.

**Acceptance Scenarios**:

1. **Given** a pending task at visible index 1, **When** I toggle index 1, **Then** the task status becomes "completed" and I see a desi confirmation message.

---

### User Story 3 - Update & Delete Tasks (Priority: P3)

As a user, I want to edit and remove tasks to fix mistakes or keep my list clean.

**Why this priority**: Required for full CRUD lifecycle.

**Independent Test**: Update a task's title and verify change; delete a task and verify it's gone from view.

**Acceptance Scenarios**:

1. **Given** task 1 "Old Title", **When** I update index 1 to "New Title", **Then** task 1 reflects the new title.
2. **Given** task at index 1, **When** I delete index 1, **Then** the list is updated and the item is gone.

### Edge Cases

- **Empty Input**: Adding or updating to an empty string (after stripping) MUST be rejected with a friendly desi error.
- **Invalid ID/Index**: Entering a non-integer or out-of-range index MUST be handled gracefully without crashing, showing a polite error.
- **Menu Choice**: Selecting a menu option outside 1-6 MUST show a "polite error message".

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST maintain state in-memory using a single global list of dictionaries.
- **FR-002**: Each task dictionary MUST contain `id` (int), `title` (str), and `completed` (bool).
- **FR-003**: System MUST auto-increment task IDs using a separate global integer counter.
- **FR-004**: System MUST normalize all text input using `.strip()`.
- **FR-005**: All display messages MUST include emojis and a mix of Hindi/English (e.g., "Shabbash! Task complete ho gaya ✅").
- **FR-006**: Main menu MUST loop until choice '6' (Exit) is selected.
- **FR-007**: Interaction MUST be via visible list numbers (1-based index) rather than internal IDs.

### Key Entities

- **Task**: The central unit of data.
  - `id`: Unique internal identifier (never reused).
  - `title`: Description of the task.
  - `completed`: Status flag (True/False).

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of tested invalid inputs (non-integers, empty strings, out-of-range indices) result in friendly error messages instead of crashes.
- **SC-002**: Every user-facing feedback message (success/failure) contains at least one emoji and one Hindi word.
- **SC-003**: User can add, view, and toggle a task in under 15 seconds.
- **SC-004**: Final code passes manual review for strict modularity (one function per feature) and is under 200 lines.
- **SC-005**: No use of classes (`class`) or external libraries.
