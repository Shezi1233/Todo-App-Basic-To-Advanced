# Tasks: Phase III Todo App (Intelligent Features)

**Input**: Design documents from `specs/003-advanced-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Add `from datetime import datetime, timedelta` import to `todo.py`
- [x] T002 Update `add_task` in `todo.py` to initialize `due_date`, `recurring`, and `last_completed` as `None`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

- [x] T003 Implement `calculate_next_due(current_due, interval)` helper in `todo.py` for Daily/Weekly/Monthly recurrence
- [x] T004 Implement overdue/reminder check helper in `todo.py` to return markers based on current time

**Checkpoint**: Foundation ready - user story implementation can now begin in priority order

---

## Phase 3: User Story 1 - Deadlines & Overdue Alerts (Priority: P1) 🎯 MVP

**Goal**: Allow users to set deadlines and see visual warnings for overdue or upcoming tasks.

**Independent Test**: Set a task due date to 5 minutes ago and verify "⚠️ OVERDUE" appears in the view. Set another to 30 minutes in the future and verify "🔔 Reminder" appears.

### Implementation for User Story 1

- [x] T005 Implement `set_due_date()` in `todo.py` with YYYY-MM-DD HH:MM input validation
- [x] T006 Update `display_tasks()` in `todo.py` to show overdue/reminder markers and formatted due dates
- [x] T007 Add "Set Due Date" option to `main_menu()` and handle the choice in `todo.py`

**Checkpoint**: User Story 1 (Deadlines) is fully functional and testable independently

---

## Phase 4: User Story 2 - Recurring Tasks (Priority: P2)

**Goal**: Automatically reschedule tasks when completed based on Daily, Weekly, or Monthly intervals.

**Independent Test**: Set a task to "Daily" recurrence, mark it complete, and verify it stays in list (pending status) with due date pushed +24 hours.

### Implementation for User Story 2

- [x] T008 Implement `set_recurrence()` in `todo.py` with check for existing due date
- [x] T009 Update `toggle_task()` in `todo.py` to execute recurrence logic (move date, reset status) for recurring items
- [x] T010 Add "Set Recurrence" option to `main_menu()` in `todo.py`
- [x] T011 Update `display_tasks()` to show the recurrence interval for a task in `todo.py`

**Checkpoint**: User Story 2 (Recurring Tasks) is fully functional and testable independently

---

## Phase 5: User Story 3 - Global Time Awareness (Priority: P3)

**Goal**: Provide a summary of time-sensitive work at app startup and through a dedicated check.

**Independent Test**: Start the app with overdue tasks present and verify the summary line "You have X overdue tasks!" appears above the menu.

### Implementation for User Story 3

- [x] T012 Implement `check_reminders()` in `todo.py` to count overdue tasks
- [x] T013 Update `main_menu()` in `todo.py` to display the overdue summary line at setiap loop iteration
- [x] T014 Add "Check Reminders" option to `main_menu()` in `todo.py`

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T015 Update exit message in `main_menu()` to warn that in-memory data will be lost in `todo.py`
- [x] T016 Ensure backward compatibility by using `.get()` for new fields in `display_tasks`, `search_tasks`, and `filter_tasks`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Can start immediately
- **Foundational (Phase 2)**: Depends on Phase 1 - BLOCKS all stories
- **User Stories (Phase 3+)**: Depend on Foundational completion. Should be done in sequence P1 → P2 → P3.

### Implementation Strategy

1. **MVP**: Complete Phase 1-3 to deliver Deadline and Overdue Alerting logic.
2. **Phase 2**: Foundational logic (T003, T004) is critical to support both Deadlines and Recurrence.
3. **Phase 4-5**: Add automation and dashboard features once the core time engine is stable.
