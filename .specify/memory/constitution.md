<!--
Sync Impact Report:
- Version change: [ALL_CAPS_IDENTIFIER] -> 1.0.0
- List of modified principles:
  - Extreme simplicity: Code samajhne aur extend karne mein 5 minute se zyada na lage.
  - Zero crashes: Har possible wrong input gracefully handle ho.
  - Console UX first: Clear formatting, emojis, Hindi/English mixed messages.
  - Strict modularity: Har feature alag function mein, global state minimal.
  - Pure in-memory: Data sirf runtime mein rahe.
  - Future-ready: Data model extendable for Phase II/III.
- Added sections: Core Standards, Phase I Constraints
- Templates requiring updates:
  - ✅ updated: .specify/templates/plan-template.md (checked logic/language)
  - ✅ updated: .specify/templates/spec-template.md (checked requirements format)
  - ✅ updated: .specify/templates/tasks-template.md (checked phases)
- Follow-up TODOs: none
-->

# In-Memory Python Todo Constitution

## Core Principles

### I. Extreme Simplicity
Code MUST be readable and extendable within 5 minutes. Logic SHOULD be straightforward, avoiding complex abstractions or intricate patterns.

### II. Zero Crashes
System MUST handle all possible invalid inputs (empty strings, non-numbers, out-of-range choices) gracefully. User MUST receive friendly feedback instead of a stack trace.

### III. Console UX First
Interface MUST provide clear formatting, emojis, and a mix of Hindi/English for a "desi" feel. Feedback MUST be immediate and visually distinct.

### IV. Strict Modularity
Every feature MUST reside in its own function. Global state MUST be kept minimal to ensure functions are predictable and testable.

### V. Pure In-Memory
Data MUST reside only in RAM during execution. No persistence (File I/O) is permitted in Phase I.

### VI. Future-Ready
The data model MUST be designed to accommodate Phase II (persistence) and Phase III (advanced features) without requiring a complete rewrite.

## Core Standards

### Technology Stack
- **Python Version**: 3.8+
- **Dependencies**: Standard library only (no external packages).
- **Project Structure**: Single-file or minimal multi-file script as per complexity.

### Data Management
- **Primary Model**: List of dictionaries `{"id": int, "title": str, "completed": bool}`.
- **ID Management**: Auto-incrementing integer IDs tracked via a global counter or sequence.

### Code Quality
- **Style**: PEP8 compliance, meaningful variable/function names.
- **Documentation**: Inline comments required for logic; verbose docstrings are optional.
- **Input Handling**: Use `.strip()` and `.lower()` for normalization. Use `try-except` for all type conversions.

## Phase I Constraints

- **Input/Output**: Strictly console-based (input/print).
- **Scope**: No File I/O, JSON, or `datetime` modules in Phase I.
- **Code Volume**: Target maximum ~200 lines for the entire application.
- **Features**: Exactly 5 core features: Add, View, Update, Delete, Toggle Complete.
- **Paradigm**: Procedural/Functional preferred; strictly no classes.

## Governance

### Amendment Process
1. Propose changes via a PHR or issue.
2. Update constitution with version bump.
3. Propagate changes to templates and active specs.

### Versioning Policy
- **MAJOR**: Phase shifts or fundamental principle changes.
- **MINOR**: New standards or expanded guidelines.
- **PATCH**: Typos and minor clarifications.

**Version**: 1.0.0 | **Ratified**: 2025-12-30 | **Last Amended**: 2025-12-30
