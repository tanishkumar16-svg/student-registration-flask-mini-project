# Student Registration System

A beginner-friendly Flask mini project.

## Features
- Home page with a registration form
- About page
- Registered students page
- POST form handling and validation for empty fields and email format
- Confirmation page after successful registration

## Run locally
1. Install Python 3.
2. Open a terminal in this folder.
3. Install dependencies: `pip install -r requirements.txt`
4. Start the app: `python app.py`
5. Open `http://127.0.0.1:5000` in your browser.

## Routes
- `/` — GET: registration form
- `/about` — GET: project information
- `/students` — GET: registrations stored during the current run
- `/register` — POST: validates and processes the form

## Note
This learning version stores registrations in memory. The list resets when the application restarts. A database is optional in the assignment.
