<!--
Sync Impact Report:
Version change: 0.0.0 (template) → 1.0.0
List of modified principles: All principles updated/added
Added sections: Non-Negotiable Rules
Removed sections: None
Templates requiring updates:
- .specify/templates/plan-template.md: ⚠ pending
- .specify/templates/spec-template.md: ⚠ pending
- .specify/templates/tasks-template.md: ⚠ pending
- .specify/templates/commands/*.md: ⚠ pending
Follow-up TODOs: None
-->
# Todo Application Constitution

## Core Principles

### 1. Code Quality
- All code must follow PEP 8 style guidelines
- Functions should not exceed 50 lines
- Use type hints for all function signatures
- Every class and public method must have a docstring
- Maximum line length: 88 characters (Black formatter standard)

### 2. Architecture Rules
- Strict MVC separation: Models don't know about Views, Views don't modify Models
- All data operations go through TaskController
- No business logic in main.py or view files
- Use dependency injection where possible

### 3. Error Handling
- Never let the application crash from user input
- Always validate input before processing
- Provide helpful error messages, not technical stack traces
- Use specific exception types, avoid bare except clauses

### 4. User Experience
- Every action must provide clear feedback
- Menu must always be visible and easy to navigate
- Use consistent formatting for all output
- Task IDs should be displayed in short format (first 8 chars of UUID)

### 5. Testing Philosophy
- Code should be testable (pure functions where possible)
- Keep I/O operations separate from logic
- Use descriptive test names that explain the scenario

### 6. Documentation Standards
- README.md must include: Setup, Usage, Features, Requirements
- CLAUDE.md must include: Development commands, Architecture notes, Extension guidance
- All specs must be versioned and stored in specs/ folder
- Comments explain "why", not "what" (code should be self-explanatory)

### 7. Version Control
- Commit after each major feature completion
- Use conventional commit messages (feat:, fix:, docs:, refactor:)
- Keep commits focused and atomic

### 8. Dependency Management
- Prefer standard library over external packages
- If adding dependencies, document the reason in constitution
- Use UV for all package operations

## Non-Negotiable Rules
1. No data persistence beyond the current session (Phase I requirement)
2. All user inputs must be validated
3. Task IDs are UUIDs (for future database compatibility)
4. Status display uses symbols: ✓ (complete), ○ (incomplete)
5. Exit option must always be available

## Governance
All PRs/reviews must verify compliance; Complexity must be justified; Use CLAUDE.md for runtime development guidance

**Version**: 1.0.0 | **Ratified**: 2025-12-04 | **Last Amended**: 2025-12-04