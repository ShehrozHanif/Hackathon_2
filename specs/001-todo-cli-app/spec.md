# Feature Specification: Todo In-Memory Python Console App

**Feature Branch**: `001-todo-cli-app`
**Created**: 2026-02-17
**Status**: Draft
**Input**: User description: "Todo In-Memory Python Console App — CLI task manager with 5 core features (Add, View, Update, Delete, Mark Complete) using Python 3.13+ and UV with in-memory storage"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add a New Task (Priority: P1)

As a user, I want to add a new task with a title and description so that I can track work I need to do. I select the "Add Task" option from the main menu, enter a required title and an optional description. The system assigns a unique auto-incremented ID and confirms the task was created.

**Why this priority**: Adding tasks is the foundational operation. Without it, no other feature can be demonstrated or tested. This is the MVP entry point.

**Independent Test**: Can be fully tested by launching the app, selecting "Add Task", providing a title and description, and verifying the confirmation message displays the assigned ID.

**Acceptance Scenarios**:

1. **Given** the app is running and main menu is displayed, **When** the user selects "Add Task" and enters title "Buy groceries" and description "Milk, eggs, bread", **Then** the system creates a task with a unique integer ID, sets status to incomplete, and displays a confirmation message with the assigned ID.
2. **Given** the user is in the Add Task flow, **When** the user enters an empty title, **Then** the system displays a clear error message "Title cannot be empty" and prompts the user to try again.
3. **Given** the user is in the Add Task flow, **When** the user enters a title but leaves description empty, **Then** the system creates the task with an empty description and confirms creation.
4. **Given** two tasks have been added with IDs 1 and 2, **When** the user adds a third task, **Then** the system assigns ID 3 (auto-incremented, never reused).

---

### User Story 2 - View All Tasks (Priority: P1)

As a user, I want to view all my tasks in a list so that I can see what needs to be done and what is already completed. I select "View Tasks" from the main menu and the system displays all tasks with their ID, title, description, and completion status.

**Why this priority**: Viewing tasks is essential for verifying all other operations (add, update, delete, mark complete). It serves as the verification layer for the entire app.

**Independent Test**: Can be tested by adding a few tasks, then selecting "View Tasks" and verifying all tasks appear with correct details and status indicators.

**Acceptance Scenarios**:

1. **Given** tasks exist in the system, **When** the user selects "View Tasks", **Then** the system displays all tasks showing ID, title, description, and status indicator (`[ ]` for incomplete, `[X]` for complete).
2. **Given** no tasks exist in the system, **When** the user selects "View Tasks", **Then** the system displays a friendly message like "No tasks found. Add a task to get started!"
3. **Given** a mix of complete and incomplete tasks exist, **When** the user views the task list, **Then** each task shows the correct status indicator matching its completion state.

---

### User Story 3 - Mark Task as Complete/Incomplete (Priority: P2)

As a user, I want to toggle a task's completion status so that I can track my progress. I select "Mark Complete" from the main menu, enter the task ID, and the system toggles the task between complete and incomplete.

**Why this priority**: Marking tasks complete is the core value proposition of a todo app. It gives meaning to the task list by allowing progress tracking.

**Independent Test**: Can be tested by adding a task, marking it complete via ID, viewing the task list to verify `[X]` status, then toggling it back to verify `[ ]` status.

**Acceptance Scenarios**:

1. **Given** an incomplete task with ID 1 exists, **When** the user selects "Mark Complete" and enters ID 1, **Then** the system toggles the task to complete and displays a confirmation message.
2. **Given** a complete task with ID 1 exists, **When** the user selects "Mark Complete" and enters ID 1, **Then** the system toggles the task back to incomplete and displays a confirmation message.
3. **Given** no task with ID 99 exists, **When** the user enters ID 99, **Then** the system displays a clear error message "Task with ID 99 not found."
4. **Given** the user is prompted for an ID, **When** the user enters non-numeric input (e.g., "abc"), **Then** the system displays a clear error message "Please enter a valid number."

---

### User Story 4 - Update an Existing Task (Priority: P2)

As a user, I want to update a task's title or description so that I can correct mistakes or add details. I select "Update Task" from the main menu, enter the task ID, and then provide new values for title and/or description.

**Why this priority**: Updating tasks allows users to refine their task list, which is important for practical usability but not as critical as creating and viewing tasks.

**Independent Test**: Can be tested by adding a task, selecting "Update Task", entering the task ID, providing a new title and/or description, then viewing the task list to verify the changes persisted while completion status remained unchanged.

**Acceptance Scenarios**:

1. **Given** a task with ID 1 exists (title: "Buy groceries", description: "Milk"), **When** the user selects "Update Task", enters ID 1, and provides new title "Buy food" and new description "Milk, eggs", **Then** the system updates both fields and displays a confirmation message.
2. **Given** a task with ID 1 exists, **When** the user selects "Update Task", enters ID 1, and leaves the title field empty (presses Enter), **Then** the system keeps the existing title unchanged.
3. **Given** a completed task with ID 1 exists, **When** the user updates its title, **Then** the completion status remains unchanged (still complete).
4. **Given** no task with ID 50 exists, **When** the user enters ID 50, **Then** the system displays "Task with ID 50 not found."

---

### User Story 5 - Delete a Task (Priority: P3)

As a user, I want to delete a task so that I can remove items I no longer need. I select "Delete Task" from the main menu, enter the task ID, and confirm the deletion.

**Why this priority**: Deletion is a lower priority since tasks can simply be marked complete. However, it is required for a clean task list and is one of the 5 mandatory features.

**Independent Test**: Can be tested by adding a task, selecting "Delete Task", entering the task ID, confirming deletion, then viewing the task list to verify the task no longer appears. Also verify the deleted ID is never reused.

**Acceptance Scenarios**:

1. **Given** a task with ID 1 exists, **When** the user selects "Delete Task", enters ID 1, and confirms deletion, **Then** the system removes the task and displays a confirmation message.
2. **Given** a task with ID 1 was deleted, **When** the user adds a new task, **Then** the new task gets the next incremented ID (not ID 1 — IDs are never reused).
3. **Given** no task with ID 99 exists, **When** the user enters ID 99, **Then** the system displays "Task with ID 99 not found."
4. **Given** the user is prompted to confirm deletion, **When** the user declines (enters "n"), **Then** the task is NOT deleted and the user returns to the main menu.

---

### User Story 6 - Navigate via Main Menu (Priority: P1)

As a user, I want a clear numbered menu so that I can easily choose which operation to perform and exit the app when done. The menu loops continuously until I explicitly choose to exit.

**Why this priority**: The menu is the entry point for all interactions. Without it, no feature is accessible.

**Independent Test**: Can be tested by launching the app, verifying the menu displays all options with numbers, selecting various options to confirm navigation works, and choosing Exit to verify the app terminates cleanly.

**Acceptance Scenarios**:

1. **Given** the app is launched, **When** the main menu is displayed, **Then** it shows numbered options: 1. Add Task, 2. View Tasks, 3. Update Task, 4. Delete Task, 5. Mark Complete, 6. Exit.
2. **Given** the main menu is displayed, **When** the user enters a valid option number, **Then** the system navigates to the corresponding feature.
3. **Given** the main menu is displayed, **When** the user enters an invalid option (e.g., "7", "abc", ""), **Then** the system displays "Invalid choice. Please try again." and re-displays the menu.
4. **Given** the user completes any operation, **When** the operation finishes, **Then** the system returns to the main menu automatically.
5. **Given** the main menu is displayed, **When** the user selects "Exit", **Then** the app displays a goodbye message and terminates cleanly.

---

### Edge Cases

- What happens when the user enters extremely long titles (500+ characters)? The system accepts them (no arbitrary length limit imposed).
- What happens when the user enters special characters in title or description? The system accepts all string input without restriction.
- What happens when the user tries to update or delete a task right after all tasks have been deleted? The system displays "No tasks found" or "Task not found" as appropriate.
- What happens when the user enters leading/trailing whitespace in a title? The system trims whitespace; if the result is empty, it rejects the title.
- What happens when the system has many tasks (100+)? The system displays all of them in the view list without pagination (simplicity principle).
- What happens when the user enters "0" or negative numbers as an ID? The system displays "Task with ID X not found."

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST display a numbered main menu with options: Add Task, View Tasks, Update Task, Delete Task, Mark Complete, and Exit.
- **FR-002**: System MUST loop the main menu until the user explicitly selects Exit.
- **FR-003**: System MUST allow users to create tasks by providing a title (required, non-empty) and description (optional).
- **FR-004**: System MUST assign each new task a unique auto-incremented integer ID starting from 1.
- **FR-005**: System MUST never reuse a deleted task's ID for new tasks.
- **FR-006**: System MUST store new tasks with completion status set to False (incomplete) by default.
- **FR-007**: System MUST display all tasks with their ID, title, description, and status indicator (`[ ]` incomplete, `[X]` complete).
- **FR-008**: System MUST display a friendly message when no tasks exist and the user requests to view tasks.
- **FR-009**: System MUST allow users to update a task's title and/or description by specifying the task ID.
- **FR-010**: System MUST preserve a task's completion status when the task is updated.
- **FR-011**: System MUST allow users to skip updating a field (keep current value) by entering empty input during update.
- **FR-012**: System MUST allow users to delete a task by specifying the task ID with a confirmation prompt.
- **FR-013**: System MUST cancel deletion if the user declines the confirmation prompt.
- **FR-014**: System MUST allow users to toggle a task's completion status between complete and incomplete by specifying the task ID.
- **FR-015**: System MUST reject empty titles (after trimming whitespace) with a clear error message.
- **FR-016**: System MUST handle invalid (non-existent) task IDs with a clear error message for all ID-based operations.
- **FR-017**: System MUST handle non-numeric input where a number is expected with a clear error message.
- **FR-018**: System MUST store all data in-memory only — no file I/O, no database, no persistence.
- **FR-019**: System MUST display a goodbye message when the user chooses to exit.

### Key Entities

- **Task**: Represents a single to-do item. Key attributes: unique integer ID (auto-incremented), title (non-empty string), description (string, can be empty), completed (boolean, defaults to False). Tasks are the only data entity in the system.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can add a new task (with title and description) in under 30 seconds of interaction.
- **SC-002**: Users can view all tasks with correct status indicators in a single operation.
- **SC-003**: Users can update any task's title or description while preserving completion status.
- **SC-004**: Users can delete any task with confirmation, and the deleted ID is never reassigned.
- **SC-005**: Users can toggle task completion status and see the change reflected immediately in the task list.
- **SC-006**: All 5 core features (Add, View, Update, Delete, Mark Complete) pass unit tests with minimum 80% code coverage.
- **SC-007**: All invalid inputs (empty titles, non-existent IDs, non-numeric input) produce clear, user-friendly error messages instead of crashes.
- **SC-008**: The application runs successfully via `uv run python src/main.py` and exits cleanly when the user selects Exit.
- **SC-009**: Code maintains clean separation of concerns across data, business logic, and presentation layers.

## Assumptions

- The user operates the app in a standard terminal/console environment.
- No concurrent users — single-user, single-session application.
- Task titles and descriptions have no maximum length constraint.
- The app does not need to sort or filter tasks — display order is insertion order.
- Confirmation prompts accept "y"/"n" (case-insensitive) as valid input.
- The description field defaults to empty string if not provided by the user.
