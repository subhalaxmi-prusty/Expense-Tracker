# Expense Tracker

A Django web application to track daily income and expenses.

## Features
- Add income and expense transactions
- Filter transactions
- Home page to view records

## Technologies Used
- Python
- Django
- HTML
- SQLite

## Project Structure
- `ExpenseTracker/` - Main Django project settings
- `tracker/` - App folder (models, views, urls)
- `templates/` - HTML templates
- `manage.py` - Django management file

## How to Run
1. Clone the repository and open the folder:
```
git clone https://github.com/subhalaxmi-prusty/Expense-Tracker.git
cd Expense-Tracker
```
2. Install Django:
```
pip install django
```
3. Create the database tables:
```
python manage.py migrate
```
4. Run the server:
```
python manage.py runserver
```
5. Open http://127.0.0.1:8000/ in your browser.

## Author
Subhalaxmi Prusty
