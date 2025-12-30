# Feature Specification: Phase III Todo App (Intelligent Features)

**Feature Branch**: `003-advanced-todo`
**Created**: 2025-12-30
**Status**: Draft
**Input**: Project Phase III description

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Deadlines & Overdue Alerts (Priority: P1)

As a user, I want to set due dates and times for my tasks so that I can see what is overdue and prioritize my work accordingly.

**Why this priority**: Fundamental for time management. Provides immediate value through warning markers.

**Independent Test**: Set a due date to 5 minutes ago, then view the list and verify the "⚠️ OVERDUE" prefix appears.

**Acceptance Scenarios**:

1. **Given** a task, **When** I set a due date in the past, **Then** the task is displayed with an overdue warning marker.
2. **Given** a task, **When** I set a due date 30 minutes into the future, **Then** the task displays a "🔔 Reminder" marker.

---

### User Story 2 - Recurring Tasks (Priority: P2)

As a user with repetitive duties, I want to set a task to recur daily, weekly, or monthly so that it automatically reschedules itself when I finish it.

**Why this priority**: Core automation feature. Reduces manual entry for routine tasks.

**Independent Test**: Set a task to "Daily" recurrence, mark it complete, and verify its status returns to pending with a new due date 24 hours later.

**Acceptance Scenarios**:

1. **Given** a recurring task, **When** I mark it complete, **Then** its `last_completed` timestamp is updated and its `due_date` is pushed forward by the interval.
2. **Given** a recurring task with no due date, **When** I try to enable recurrence, **Then** I am prompted to set an initial due date first.

---

### User Story 3 - Global Time Awareness (Priority: P3)

As a user opening the app, I want to see a summary of my time-sensitive work so I don't miss anything important.

**Why this priority**: Usability polish. Provides a "dashboard" feel to the CLI.

**Independent Test**: Start the app with 2 overdue tasks and verify a summary line like "You have 2 overdue tasks!" appears at the menu load.

**Acceptance Scenarios**:

1. **Given** overdue tasks exist, **When** the menu loads or I manually "Check Reminders", **Then** a total count of overdue items is displayed.

### Edge Cases

- **Invalid Date Format**: Entering "Dec 30" or "2025/12/30" MUST trigger a clear format error and request input in "YYYY-MM-DD" format.
- **February 29th/Month End**: Rescheduling a "Monthly" task on the 31st MUST correctly land on the last day of the following month (standard library date utils preferred).
- **In-Memory Reset**: Since the app is in-memory, all timers/due dates are runtime-only; this MUST be clearly mentioned in help/exit text.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST use the `datetime` module for all time-based logic.
- **FR-002**: Each task dictionary MUST include `due_date` (datetime/None), `recurring` (str/None), and `last_completed` (datetime/None).
- **FR-003**: System MUST support "Daily", "Weekly", and "Monthly" recurrence intervals.
- **FR-004**: System MUST automatically calculate the next due date when a recurring task is completed.
- **FR-005**: Display view MUST highlight overdue tasks with "⚠️ OVERDUE" and tasks due within 1 hour with "🔔 Reminder".
- **FR-006**: Main menu MUST be updated with Set Recurrence, Set Due Date, and Check Reminders.

### Key Entities

- **Task (Advanced)**:
  - `due_date`: Precision timestamp for deadlines.
  - `recurring`: Interval identifier (Daily/Weekly/Monthly/None).
  - `last_completed`: Historical timestamp for calculation.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Date parsing successfully handles all valid "YYYY-MM-DD" and "HH:MM" combinations.
- **SC-002**: Automatic rescheduling correctly increments dates across month/year boundaries (e.g., Dec 31 -> Jan 01).
- **SC-003**: The menu summary correctly reflects the count of overdue tasks atทุก runtime moment.
- **SC-004**: App logic handles existing Phase II tasks without due dates gracefully (showing "No due date").
