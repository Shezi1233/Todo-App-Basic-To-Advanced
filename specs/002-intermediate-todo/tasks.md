# Tasks: Phase II Todo App (Organization & Usability)

**Input**: Design documents from `/specs/002-intermediate-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md

**Tests**: Manual verification is required to ensure English-only UI and feature correctness.

**Organization**: Tasks follow the priority order from spec.md: Setup -> Categorization (US1) -> Discoverability (US2) -> Sorting (US3).

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Preparing code for extension and Standard English enforcement.

- [ ] T001 Verify and enforce Standard English across all existing strings in todo.py
- [ ] T002 Implement `safe_get()` or dictionary defaults to handle Phase I task data in todo.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure for priorities and tags.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T003 Update `add_task()` to include `priority` (default "Medium") and `tags` (empty list) in todo.py
- [ ] T004 Enhance `display_tasks()` to show Priority and Tags in formatted output in todo.py

**Checkpoint**: Foundation ready - basic list view is updated.

---

## Phase 3: User Story 1 - Categorize Tasks (Priority: P1)

**Goal**: Users can set priority and manage tags.

**Independent Test**: Create task, set priority to High, add tags "work, urgent", view list to verify.

### Implementation for User Story 1

- [ ] T005 [P] [US1] Implement `set_priority()` function (menu + validation) in todo.py
- [ ] T006 [P] [US1] Implement `manage_tags()` function (comma-separated parsing + normalization) in todo.py
- [ ] T007 [US1] Connect tags and priority functions to main menu options in todo.py

**Checkpoint**: User Story 1 is fully functional.

---

## Phase 4: User Story 2 - Discoverability (Priority: P2)

**Goal**: Users can search and filter their tasks.

**Independent Test**: Run search for a keyword; verify results. Run filter by priority; verify results.

### Implementation for User Story 2

- [ ] T008 [P] [US2] Implement keyword `search_tasks()` function in todo.py
- [ ] T009 [P] [US2] Implement `filter_tasks()` function with sub-menu (Status, Priority, Tag) in todo.py
- [ ] T010 [US2] Connect search and filter functions to main menu options in todo.py

**Checkpoint**: Discoverability features ready.

---

## Phase 5: User Story 3 - Structured Views (Priority: P3)

**Goal**: Users can sort tasks in temporary views.

**Independent Test**: Sort by alphabetical title; verify original list order remains unchanged.

### Implementation for User Story 3

- [ ] T011 [P] [US3] Implement `sort_tasks()` function with custom sorting keys in todo.py
- [ ] T012 [US3] Connect sort function to main menu option in todo.py

**Checkpoint**: Full Phase II feature set complete.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: UX consistency and final audit.

- [ ] T013 Audit all new prompts for "Professional Standard English" compliance in todo.py
- [ ] T014 Conduct final manual verification of all US combinations and edge cases in todo.py

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup & Foundation (Phases 1-2)**: MUST be complete first to support organized views.
- **User Story 1 (P1)**: Prerequisite for US2/US3 to ensure tasks have data to search/filter/sort.
- **Polish (Phase 6)**: Final formatting pass.

### Implementation Strategy

1. **Phase 1-3**: Modernize the app and add core categorization.
2. **Phase 4-5**: Add advanced discovery and viewing tools.
3. **Phase 6**: UI consistency check.
