# Expense Tracker Web


## Project Introduction
A simple and lightweight **personal income & expense management web application** built with Flask. It supports full CRUD operations on billing records and provides basic data statistics and filtering capabilities.

![Dashboard List View](screenshots/dashboard-list.png)
![Dashboard Charts View](screenshots/dashboard-charts.png)

## Features
- User login authentication page
- Full CRUD operations for billing records (add, delete, edit, view)
- Data filtering by date range and record type
- Basic income & expense statistics with visual charts
- CSV data export support

## Tech Stack
- Backend: Flask / python
- Database: SQLite
- Template Engine: Jinja2
- Frontend: HTML / CSS



## Architecture
The project follows a three-layer architecture to keep code organized and easy to maintain.

- **View Layer**: Located in `app.py`, handles URL routing and page rendering
- **Business Logic Layer**: Located in `stats_service.py`, processes data calculations and business rules
- **Data Access Layer**: Located in `database/` folder, handles all SQLite CRUD operations


## How to Run
Follow the steps below to run the project locally.
1. Install dependencies
    ```bash
    pip install flask

2. Initialize the database
    ```bash
    python init_db.py

3. Start the application
    ```bash
    python app.py

After startup, visit `http://127.0.0.1:5000` in your browser. You will first enter the login page, and access the main dashboard after logging in.


## Project Structure
| Folder / File | Description |
|---------------|-------------|
| app.py        | Main entry of the Flask application, contains all routes |
| stats_service.py | Business logic layer for data statistics and processing |
| database/     | Database operations layer, contains SQLite CRUD logic |
| templates/    | Stores all HTML page templates, including login page, dashboard, expense forms and filter page |
| static/       | Stores static files like CSS styles |
| init_db.py    | Database initialization script |