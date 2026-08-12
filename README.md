TaskFlow CLI — Simple Command-Line Task Manager

TaskFlow CLI is a simple, menu-driven command-line task management application built with Python.

It allows users to create, view, complete, delete, search, and filter tasks. Task data is automatically stored in a local JSON file, allowing tasks to persist between program runs.

This project was developed as part of the Simple CLI-Based Application internship task.

Features

- Add new tasks
- Add task title and description
- Set optional due dates
- Set task priority: Low, Medium, or High
- View all tasks in a formatted table
- Mark tasks as completed
- Delete tasks with confirmation
- Search and filter tasks by status
- Filter tasks by priority
- Display task completion progress
- Validate user input
- Store tasks locally using JSON
- Preserve tasks between application runs
- Graceful handling of missing or corrupted data files

Technologies Used

- Programming Language: Python
- Data Storage: JSON
- Libraries:
  - "json"
  - "os"
  - "datetime"

All libraries used in the project are part of Python's standard library.

Requirements

- Python 3.x
- No external packages are required.

Project Structure

TaskFlow-CLI/
│
├── taskflow.py
├── README.md
└── tasks.json

«"tasks.json" is automatically created by the application when the first task is added.»

How to Run

1. Clone the Repository

git clone https://github.com/Harsh23vici/TaskFlowCLI.git

2. Open the Project Directory

cd TaskFlow-CLI

3. Run the Application

python taskflow.py

On some Windows systems, you can also use:

py taskflow.py

Application Menu

When the application starts, the following menu is displayed:

========================================
       TaskFlow CLI - Task Manager
========================================
1. Add Task
2. View All Tasks
3. Mark Task as Complete
4. Delete Task
5. Search / Filter Tasks
6. Exit

Task Information

Each task contains the following information:

Field| Description
ID| Unique numeric identifier
Title| Name of the task
Description| Optional task details
Due Date| Optional date in YYYY-MM-DD format
Priority| Low, Medium, or High
Status| Pending or Completed

Input Validation

The application includes basic input validation to provide a better user experience.

Examples:

- Task title cannot be empty.
- Due date must use "YYYY-MM-DD" format.
- Priority must be "low", "medium", or "high".
- Menu choices must be within the available range.
- Invalid task IDs are handled properly.
- Task deletion requires confirmation.

Example:

Priority (low/medium/high): urgent
-> Priority must be one of: low, medium, high

Data Persistence

TaskFlow CLI stores task information in a local file named:

tasks.json

This allows tasks to remain available even after the application is closed and started again.

Example stored task:

{
  "id": 1,
  "title": "Complete DSA Assignment",
  "description": "Complete linked list questions",
  "due_date": "2026-08-20",
  "priority": "high",
  "status": "pending"
}

Example Usage

Welcome to TaskFlow CLI!

========================================
       TaskFlow CLI - Task Manager
========================================
1. Add Task
2. View All Tasks
3. Mark Task as Complete
4. Delete Task
5. Search / Filter Tasks
6. Exit

Enter your choice: 1

--- Add New Task ---
Task title: Complete DSA Assignment
Description (optional): Practice linked list problems
Due date (YYYY-MM-DD, optional): 2026-08-20
Priority (low/medium/high): high

Task #1 added successfully.

Project Objectives

The main objectives of this project are:

- Build a simple command-line application.
- Implement menu-driven navigation.
- Practice Python functions and data structures.
- Implement file-based data persistence.
- Add basic input validation.
- Demonstrate clean and modular code.
- Provide a practical task management solution.

Future Enhancements

Possible future improvements include:

- Update existing tasks
- Task categories and tags
- Task sorting by due date or priority
- User authentication
- Database integration
- Reminder notifications
- Web-based interface
- Team collaboration features

Author

Harsh Singh

TaskFlow CLI was developed as part of an internship assignment to demonstrate basic Python programming, CLI application development, input validation, and data persistence.