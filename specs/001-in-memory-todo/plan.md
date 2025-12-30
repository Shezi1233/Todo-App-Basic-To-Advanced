# Implementation Plan: In-Memory Python Todo App

**Branch**: `001-in-memory-todo` | **Date**: 2025-12-30 | **Spec**: [specs/001-in-memory-todo/spec.md](spec.md)
**Input**: Feature specification from `/specs/001-in-memory-todo/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

The goal is to implement a basic terminal-based Todo application using Python 3.8+ standard library. The app will support Add, View, Update, Delete, and Toggle operations with all data stored in a global in-memory list. A "Desi UX" (Hindi-English mix + emojis) is mandatory for all user interactions.

## Technical Context

**Language/Version**: Python 3.8+
**Primary Dependencies**: Standard library only (no external packages)
**Storage**: In-memory (List of dictionaries)
**Testing**: Manual verification (standard for Phase I)
**Target Platform**: Any CLI (Windows/macOS/Linux)
**Project Type**: Single file script
**Performance Goals**: Instant CLI response
**Constraints**: <200 lines of code, No classes, No file I/O
**Scale/Scope**: Maximum 5 core features + menu loop

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] **Extreme Simplicity**: Plan uses basic procedural functions.
- [x] **Zero Crashes**: `try-except` mandated for numeric inputs.
- [x] **Console UX First**: Specific UX principles included in requirements.
- [x] **Strict Modularity**: Each CLI feature mapped to a specific function.
- [x] **Pure In-Memory**: Global `tasks` list only.
- [x] **Future-Ready**: Dictionary model `{"id": int, "title": str, "completed": bool}` matches long-term needs.

## Project Structure

### Documentation (this feature)

```text
specs/001-in-memory-todo/
├── plan.md              # This file
├── research.md          # Decision log
├── data-model.md        # Task dictionary structure
├── quickstart.md        # Local execution guide
├── checklists/          # spec quality validation
└── spec.md              # Requirements
```

### Source Code (repository root)

```text
todo.py                 # Main entry point (single file)
```

**Structure Decision**: Single project as per Phase I constraints (~200 lines max).

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| none | n/a | n/a |
