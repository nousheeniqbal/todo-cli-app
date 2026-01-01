---

description: "Task list for CLI Todo App implementation"
---

# Tasks: CLI Todo App

**Input**: Design documents from `/specs/1-cli-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The feature specification requires comprehensive test coverage following TDD approach.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan in src/, tests/, specs_history/
- [X] T002 Initialize Python 3.13+ project with pytest dependencies in pyproject.toml
- [X] T003 [P] Configure linting and formatting tools (black, flake8) in pyproject.toml
- [X] T004 Create documentation files: README.md, CLAUDE.md, CONSTITUTION.txt

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T005 [P] Create base Task model in src/models/task.py with id, title, description, completed fields
- [X] T006 [P] Create TaskService in src/services/task_service.py with in-memory storage
- [X] T007 Configure error handling and validation infrastructure in models and services
- [X] T008 Setup __init__.py files in src/, src/models/, src/services/, src/cli/
- [X] T009 Create conftest.py for test configuration in tests/

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add a New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add a new task with a title and description so that they can keep track of things they need to do.

**Independent Test**: User can execute the add command with a title and description, and the task appears in the task list with an auto-assigned ID and incomplete status.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T010 [P] [US1] Unit test for Task model validation in tests/unit/test_task.py
- [X] T011 [P] [US1] Unit test for TaskService.add_task method in tests/unit/test_task_service.py
- [X] T012 [P] [US1] Integration test for add command in tests/integration/test_cli.py

### Implementation for User Story 1

- [X] T013 [P] [US1] Implement Task model with validation in src/models/task.py
- [X] T014 [US1] Implement TaskService.add_task method in src/services/task_service.py
- [X] T015 [US1] Implement CLI add command handler in src/cli/cli_interface.py
- [X] T016 [US1] Add validation for title and description in src/models/task.py
- [X] T017 [US1] Implement auto-incrementing ID generator in src/services/task_service.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View/List All Tasks (Priority: P1)

**Goal**: Enable users to view all tasks so that they can see what they need to do and track their progress.

**Independent Test**: User can execute the view command and see all tasks with their ID, title, description (truncated if long), and completion status.

### Tests for User Story 2 ⚠️

- [X] T018 [P] [US2] Unit test for TaskService.get_all_tasks method in tests/unit/test_task_service.py
- [X] T019 [P] [US2] Integration test for list command in tests/integration/test_cli.py

### Implementation for User Story 2

- [X] T020 [US2] Implement TaskService.get_all_tasks method in src/services/task_service.py
- [X] T021 [US2] Implement CLI list command handler in src/cli/cli_interface.py
- [X] T022 [US2] Add task display formatting with truncation in src/cli/cli_interface.py
- [X] T023 [US2] Add status indicators ([ ] or [✓]) in src/cli/cli_interface.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Task as Complete (Priority: P2)

**Goal**: Enable users to mark tasks as complete so that they can track their progress and focus on remaining tasks.

**Independent Test**: User can execute the complete command with a task ID, and the task status changes from incomplete to complete.

### Tests for User Story 3 ⚠️

- [X] T024 [P] [US3] Unit test for TaskService.toggle_task_completion method in tests/unit/test_task_service.py
- [X] T025 [P] [US3] Integration test for done command in tests/integration/test_cli.py

### Implementation for User Story 3

- [X] T026 [US3] Implement TaskService.toggle_task_completion method in src/services/task_service.py
- [X] T027 [US3] Implement CLI done command handler in src/cli/cli_interface.py
- [X] T028 [US3] Add error handling for invalid task IDs in src/services/task_service.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Update an Existing Task (Priority: P3)

**Goal**: Enable users to update a task's title or description so that they can correct mistakes or modify task details.

**Independent Test**: User can execute the update command with a task ID and new title/description, and the task details are updated.

### Tests for User Story 4 ⚠️

- [X] T029 [P] [US4] Unit test for TaskService.update_task method in tests/unit/test_task_service.py
- [X] T030 [P] [US4] Integration test for update command in tests/integration/test_cli.py

### Implementation for User Story 4

- [X] T031 [US4] Implement TaskService.update_task method in src/services/task_service.py
- [X] T032 [US4] Implement CLI update command handler in src/cli/cli_interface.py
- [X] T033 [US4] Add validation for updated title and description in src/services/task_service.py

---

## Phase 7: User Story 5 - Delete a Task (Priority: P3)

**Goal**: Enable users to delete tasks they no longer need so that they can keep their task list clean and focused.

**Independent Test**: User can execute the delete command with a task ID, and the task is removed from the list.

### Tests for User Story 5 ⚠️

- [X] T034 [P] [US5] Unit test for TaskService.delete_task method in tests/unit/test_task_service.py
- [X] T035 [P] [US5] Integration test for delete command in tests/integration/test_cli.py

### Implementation for User Story 5

- [X] T036 [US5] Implement TaskService.delete_task method in src/services/task_service.py
- [X] T037 [US5] Implement CLI delete command handler in src/cli/cli_interface.py
- [X] T038 [US5] Ensure permanent ID gaps after deletion in src/services/task_service.py

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T039 [P] Add comprehensive error handling and user-friendly messages in src/cli/cli_interface.py
- [X] T040 [P] Add input validation for all CLI commands in src/cli/cli_interface.py
- [X] T041 Add main application entry point in src/main.py
- [X] T042 Add help and quit commands in src/cli/cli_interface.py
- [X] T043 [P] Add additional unit tests in tests/unit/
- [X] T044 Run quickstart.md validation and ensure all features work correctly
- [X] T045 Update README.md with complete usage instructions

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Constitution Compliance Check

*GATE: Must pass before task execution*

- [X] All tasks follow minimalist design principles (YAGNI)
- [X] Implementation maintains CLI-only interface approach
- [X] Test-first approach is planned (TDD mandatory)
- [X] In-memory data management approach confirmed
- [X] Type safety and error handling requirements addressed
- [X] Clean code architecture practices maintained

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Unit test for Task model validation in tests/unit/test_task.py"
Task: "Unit test for TaskService.add_task method in tests/unit/test_task_service.py"
Task: "Integration test for add command in tests/integration/test_cli.py"

# Launch all implementation for User Story 1 together:
Task: "Implement Task model with validation in src/models/task.py"
Task: "Implement TaskService.add_task method in src/services/task_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence