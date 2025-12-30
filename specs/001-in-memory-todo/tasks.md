# Tasks: In-Memory Python Todo App

**Input**: Design documents from `/specs/001-in-memory-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md

**Tests**: Manual testing is prioritized as per the specification. No automated tests requested for Phase I.

**Organization**: Tasks are grouped by foundational phase and user stories to enable incremental delivery.

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Initialize `todo.py` with file header and shebang in todo.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T002 Initialize global state (`tasks` list and `id_counter`) in todo.py
- [x] T003 Implement `display_tasks()` function (header + enumeration + emojis) in todo.py
- [x] T004 Implement `main_menu()` loop and entry point (`if __name__ == "__main__":`) in todo.py

**Checkpoint**: Foundation ready - basic loop and state management are in place.

---

## Phase 3: User Story 1 - Add & View Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can create tasks and see them immediately.

**Independent Test**: Run app, select 'Add', enter "Test Task", then select 'View' to see the task.

### Implementation for User Story 1

- [x] T005 [P] [US1] Implement `add_task()` function (input stripping + validation + ID increment) in todo.py
- [x] T006 [US1] Connect `add_task()` to menu option 1 in todo.py
- [x] T007 [US1] Connect `display_tasks()` to menu option 2 in todo.py

**Checkpoint**: User Story 1 (MVP) is fully functional.

---

## Phase 4: User Story 2 - Toggle Completion (Priority: P2)

**Goal**: Users can mark tasks as completed/pending.

**Independent Test**: View list, select 'Toggle', provide index, verify status emoji changes.

### Implementation for User Story 2

- [x] T008 [P] [US2] Implement `toggle_task()` function (index validation + boolean inversion) in todo.py
- [x] T009 [US2] Connect `toggle_task()` to menu option 5 in todo.py

**Checkpoint**: Toggle functionality ready.

---

## Phase 5: User Story 3 - Update & Delete Tasks (Priority: P3)

**Goal**: Users can edit titles and remove tasks.

**Independent Test**: Update a task and verify title; delete a task and verify it's removed from list.

### Implementation for User Story 3

- [x] T010 [P] [US3] Implement `update_task()` function (index validation + title replacement) in todo.py
- [x] T011 [P] [US3] Implement `delete_task()` function (index validation + removal + success message) in todo.py
- [x] T012 [US3] Connect `update_task()` and `delete_task()` to menu options 3 and 4 in todo.py

**Checkpoint**: Full CRUD lifecycle complete.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Desi UX enhancements and final verification

- [x] T013 [P] Audit all input/print calls for Desi UX compliance (Hindi/English mix + emojis) in todo.py
- [x] T014 [P] Verify robust error handling (try-except) for all numeric inputs in todo.py
- [x] T015 Final manual verification against all spec success criteria

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on T001. BLOCKS all user stories.
- **User Stories (Phase 3+)**: Depend on Foundational (Phase 2).
  - US1 (MVP) must be implemented first to enable data entry.
  - US2 & US3 use the display logic from US1.
- **Polish (Phase 6)**: Final formatting pass.

### Implementation Strategy

1. **Phase 1-3**: Complete Setup, Foundation, and US1 to have a minimum usable app.
2. **Phase 4-5**: Add management features (Toggle, Update, Delete).
3. **Phase 6**: Final UX polish.
