# Movie Watchlist Application
A full-stack Django web application to track movies, record personal ratings, update watch statuses, and search through your movie collection.

---

## Features
* **Movie CRUD Operations:** Add new movies, edit details, and remove entries.
* **Watch Status Toggle:** Mark movies as "Watched" or "Unwatched" with a single click.
* **Search Functionality:** Filter movies by title directly from the search bar with a "Clear Search" reset button.
* **Automatic Timestamps & Sorting:** Movies display the date added and are sorted by newest entries first.
* **Form Validation:** Includes positive release year restrictions and 1–5 personal rating limits.

---

## Tech Stack & Setup
* **Backend:** Python 3.13, Django
* **Database:** SQLite3
* **Frontend:** HTML5, CSS (Assisted by Google Gemini for templating and semantic structure)

---

## Local Setup Instructions
Follow these steps to run the application locally on your machine:

### 1. Clone the repository
```bash
git clone [https://github.com/](https://github.com/)<YOUR-GITHUB-USERNAME>/movie-watchlist-web-application.git
cd movie-watchlist-web-application
```

### 2. Create and activate a virtual environment
#### macOS / Linux
python3 -m venv venv
source venv/bin/activate

#### Windows
python -m venv venv
venv\Scripts\activate

### 3. Install Django
pip install django

### 4. Apply Database Migrations
python manage.py makemigrations

python manage.py migrate

### 5. Start the Development Server
python manage.py runserver

Open your browser and visit: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
