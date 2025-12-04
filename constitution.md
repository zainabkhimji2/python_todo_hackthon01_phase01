# Project Constitution: Todo CLI Application

**Project Name**: Todo CLI Application
**Version**: 0.1.0
**Last Updated**: 2025-12-04
**Status**: Active Development

## Vision & Purpose

This project provides a simple, efficient command-line todo application for managing daily tasks. It emphasizes clean architecture, user-friendly interface, and reliable in-memory task management.

## Core Principles

### 1. Code Quality
- Follow PEP 8 style guidelines for Python code
- Use type hints for all function parameters and return values
- Include comprehensive docstrings for all classes and functions
- Keep functions small and focused on a single responsibility
- Maintain clear separation between Model, View, and Controller layers

### 2. Architecture Rules
- **MVC Pattern**: Strict separation between data (models), presentation (views), and logic (controllers)
- **Single Responsibility**: Each module, class, and function has one clear purpose
- **Dependency Direction**: Controllers depend on models and views, but models never depend on controllers or views
- **No Circular Dependencies**: Clean, unidirectional dependency flow

### 3. User Experience
- Clear, immediate feedback for all user actions
- Intuitive menu navigation with numbered options
- Helpful error messages that guide users to correct their input
- Consistent formatting and visual indicators throughout
- Graceful handling of edge cases and invalid input

### 4. Error Handling
- Validate all user input at the point of entry
- Provide specific, actionable error messages
- Never crash or exit unexpectedly
- Handle KeyboardInterrupt (Ctrl+C) gracefully
- Catch and log unexpected errors with helpful context

### 5. Data Management
- All data stored in-memory for session duration only
- Use UUID4 for unique task identifiers
- Display only first 8 characters of UUID for user convenience
- Maintain data integrity through validation methods
- Clear all data on application exit

### 6. Testing & Validation
- Manually test all CRUD operations (Create, Read, Update, Delete)
- Verify error handling with invalid inputs
- Test edge cases (empty titles, non-existent IDs, etc.)
- Ensure clean exit and proper session management
- Validate menu navigation flow

## Non-Negotiable Rules

### Task Identification
- Tasks MUST use UUID4 for unique identification
- Display MUST show only first 8 characters of UUID
- System MUST accept both full UUID and short ID for lookups

### Date Formatting
- Creation dates MUST be formatted as: "Dec 7, 2025 10:30 AM"
- Use datetime.strftime with format: "%b %d, %Y %I:%M %p"

### Status Symbols
- Complete tasks MUST show: ✓
- Pending tasks MUST show: ○
- Status symbols MUST be consistent throughout the application

### Menu Behavior
- Menu MUST clear screen before displaying (use os.system('clear'))
- All user inputs MUST be stripped of leading/trailing whitespace
- Empty required inputs MUST be rejected with helpful error message
- Menu MUST provide option 6 for clean exit

### Input Validation
- Task titles CANNOT be empty or whitespace-only
- Task IDs MUST be validated before operations
- All string inputs MUST be stripped before processing
- Optional inputs (like description) MAY be empty

## Technical Standards

### Dependencies
- Python 3.12+ (specified in pyproject.toml as >=3.12)
- UV package manager for dependency management
- Standard library only (uuid, datetime, enum, os, sys)
- No external dependencies for core functionality

### File Structure
```
project_root/
├── constitution.md          # This file
├── README.md               # User documentation
├── CLAUDE.md              # Development guidelines
├── pyproject.toml         # Project configuration
├── specs/                 # Feature specifications
│   └── 001-todo-cli-app/
│       ├── spec.md
│       ├── plan.md
│       └── tasks.md
└── src/                   # Source code
    ├── __init__.py
    ├── main.py           # Application entry point
    ├── models/           # Data models
    │   ├── __init__.py
    │   └── task.py
    ├── controllers/      # Business logic
    │   ├── __init__.py
    │   └── task_controller.py
    └── views/           # Display layer
        ├── __init__.py
        └── task_view.py
```

### Code Style
- **Indentation**: 4 spaces (no tabs)
- **Line Length**: Maximum 100 characters (PEP 8 allows 79-99)
- **Imports**: Grouped (standard library, third-party, local) with blank lines
- **Naming Conventions**:
  - Classes: PascalCase (e.g., TaskManager)
  - Functions/Methods: snake_case (e.g., add_task)
  - Constants: UPPER_SNAKE_CASE (e.g., MAX_TITLE_LENGTH)
  - Private members: _leading_underscore (e.g., _tasks)

### Documentation Requirements
- Every module MUST have a module-level docstring
- Every class MUST have a class docstring explaining purpose
- Every public method MUST have a docstring with:
  - Brief description
  - Args section (if parameters exist)
  - Returns section (if return value exists)
  - Raises section (if exceptions are raised)

## Development Workflow

### Adding New Features
1. Document requirements in specs/ directory
2. Update tasks.md with implementation tasks
3. Implement following MVC pattern
4. Test manually with various inputs
5. Update documentation (README, CLAUDE.md)
6. Mark tasks as complete in tasks.md

### Code Review Checklist
- [ ] Follows MVC architecture
- [ ] Type hints on all functions
- [ ] Comprehensive docstrings
- [ ] Input validation present
- [ ] Error handling implemented
- [ ] Manual testing completed
- [ ] Documentation updated

## Maintenance & Evolution

### Backward Compatibility
- Data format changes require migration plan
- API changes must maintain compatibility where possible
- Breaking changes require version bump and clear documentation

### Performance Considerations
- In-memory storage suitable for up to 10,000 tasks
- O(1) lookups by task ID using dictionary
- O(n log n) sorting for display (acceptable for typical usage)

### Future Considerations
- Potential file-based persistence
- Command-line arguments for batch operations
- Export/import functionality
- Task filtering and search
- Task categories or tags

## Contact & Contribution

For questions, issues, or contributions:
- Review this constitution first
- Check existing documentation
- Follow established patterns
- Test thoroughly before submission

---

**Remember**: This constitution is a living document. Update it as the project evolves, but always maintain the core principles and non-negotiable rules.
