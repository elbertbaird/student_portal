# Student Portal

Simple Flask demo app for managing student records (CRUD).  
Built for local/dev use — demonstrates Flask routes, forms, and a small SQLite DB.

## Features
- Add / edit / delete student records
- Simple search (by first/last name)
- Server-side form validation (WTForms)
- Small, easy-to-run single-file app structure suitable for demos
- app.py - flask app and routes
- models.py - SQLAlchemy models
- forms.py - WTForms forms
- templates/ - HTML templates
- static/ - CSS and static assets

## Requirements
- Python 3.8+  
- See `requirements.txt` for exact packages

## Setup (Windows, using PowerShell)
1. Create & activate virtual environment:
   ```powershell
   py -3 -m venv .venv
   powershell -ExecutionPolicy Bypass -File .venv\Scripts\Activate.
   
2. Install dependencies:
    python -m pip install -r requirements.txt

3. Run the app:
    python app.py
    Open http://127.0.0.1:5000/ in your browser

