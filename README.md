# Command-Line To-Do List App

A simple command-line to-do list application built in Python. It lets you add, view, complete, and delete tasks, and saves your list to a file so your tasks persist between sessions.

## Features
- Add new tasks
- View all tasks with their completion status
- Mark tasks as done
- Delete tasks
- Tasks are saved automatically to a JSON file, so they remain after you close the program

## Technologies Used
- Python 3
- JSON for data storage (using Python's built-in `json` module)
- File handling with the `os` module

## How to Run
1. Make sure you have Python 3 installed.
2. Clone or download this repository.
3. Open a terminal in the project folder.
4. Run the program:

## How It Works
- Each task is stored as a dictionary with a title and a "done" status.
- All tasks are kept in a list and saved to `tasks.json`.
- When the program starts, it loads any existing tasks from the file.
- After every change (add, complete, delete), the updated list is saved back to the file.

## What I Learned
Building this project helped me practise core Python fundamentals:
- Functions and how to organise code into reusable pieces
- Working with lists and dictionaries
- Reading from and writing to files
- Handling user input and validating it
- Using loops and conditional logic to drive a menu

## Author
**Junior Sibeko**  
Application Development student at Varsity College (The IIE)  
[LinkedIn](https://www.linkedin.com/in/junior-sibeko-207bbb344) · [GitHub](https://github.com/jr-sibeko)