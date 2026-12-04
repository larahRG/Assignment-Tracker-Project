# Assignment Tracker

## Project Description

Assignment Tracker is a web application that helps students organize their school assignments, manage deadlines, and track completed schoolwork.

## Features

- Add assignments with a name, subject, and due date.
- View assignments in order of their due dates.
- Mark assignments as completed.
- Delete assignments that are no longer needed.
- Store assignments locally using an SQLite database.
- Display assignments through a simple and organized interface.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- GitHub

## How to Run the Project

### Requirements

- Python 3.9 or newer
- Git
- A web browser

### Step 1: Clone the repository

```bash
git clone https://github.com/larahRG/Assignment-Tracker-Project.git
```

### Step 2: Open the project folder

```bash
cd Assignment-Tracker-Project
```

### Step 3: Create a virtual environment

```bash
python3 -m venv .venv
```

### Step 4: Activate the virtual environment

On Mac or Linux:

```bash
source .venv/bin/activate
```

On Windows Command Prompt:

```bash
.venv\Scripts\activate.bat
```

### Step 5: Install the required dependencies

```bash
python3 -m pip install -r requirements.txt
```

On Windows, use `python` instead of `python3` if necessary.

### Step 6: Run the application

```bash
python3 app.py
```

### Step 7: Open the application

Open your web browser and visit:

http://127.0.0.1:5000

The SQLite database is created automatically when the application starts.

To stop the application, press Control + C in the terminal.

## Current Limitations

The application does not currently support user accounts, editing existing assignments, automatic deadline reminders, or synchronization across multiple devices.

The current version focuses on the essential assignment management features rather than more complex functionality.

The application is designed to run locally and is not currently configured for production hosting.

## Future Improvements

If I had another two weeks to work on this project, I would:

- Add the ability to edit existing assignments.
- Add deadline reminders.
- Highlight overdue assignments.
- Add filters for subjects and completion status.
- Improve the layout for mobile devices.
- Add automated tests.

## Screenshots

### Assignment Tracker in Action

![Assignment Tracker](assignments.png)

This screenshot shows assignments with their subjects,
due dates, and completion status.
## Credits and Acknowledgments

- Flask: Used to create the web application and handle routes.
- SQLite: Used to store assignment information.
- Python: Used for the backend application logic.
- Jinja: Used to display assignment data in the HTML template.
- ChatGPT (OpenAI): Used for assistance with troubleshooting, setup instructions, code comments, and README documentation.

## Repository

https://github.com/larahRG/Assignment-Tracker-Project
