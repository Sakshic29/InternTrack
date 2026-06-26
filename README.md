# 🎯 InternTrack – Job Application Tracking System

A full-stack web application built with **Python & Django** to help students
and job seekers organize, track, and manage their job/internship applications
in one place.

---

## 🚀 Features

- 🔐 **User Authentication** – Register, Login, Logout with session management
- 📋 **Application Tracking** – Add, view, edit, and delete job applications
- 📁 **Resume Upload** – Attach resume files to each application
- 🔍 **Search & Filter** – Filter applications by company, role, or status
- 📊 **Analytics Dashboard** – Visual stats showing applications by status
- 🎨 **Responsive UI** – Clean interface built with Tailwind CSS

---

## 🛠️ Tech Stack

| Layer        | Technology              |
|--------------|-------------------------|
| Backend      | Python, Django          |
| Database     | SQLite (Django ORM)     |
| Frontend     | HTML, Tailwind CSS      |
| Auth         | Django Built-in Auth    |
| File Handling| Django Media & Pillow   |

---

## 📁 Project Structure

```
InternTrack/
├── interntrack/        # Django config (settings, urls)
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── jobs/               # Core app
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── templates/
│       └── jobs/
│           ├── dashboard.html
│           ├── list.html
│           ├── form.html
│           └── confirm_delete.html
├── accounts/           # Auth app
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── templates/
│       └── accounts/
│           ├── login.html
│           └── register.html
├── templates/
│   └── base.html
├── media/
│   └── resumes/
├── db.sqlite3
└── manage.py
```

---

## ⚙️ Setup & Installation

```bash
# 1. Clone the repository
git clone https://github.com/Sakshic29/InternTrack.git
cd InternTrack

# 2. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# 3. Install dependencies
pip install django pillow

# 4. Run migrations
python manage.py makemigrations
python manage.py migrate

# 5. Create admin user (optional)
python manage.py createsuperuser

# 6. Start the server
python manage.py runserver
```

Visit **http://127.0.0.1:8000** in your browser.

---

## 💡 Concepts Demonstrated

- Django MVT Architecture
- Django ORM & Database Migrations
- User Authentication & Authorization
- CRUD Operations
- File Uploads & Media Handling
- Search & Filter with Query Parameters
- Aggregation Queries for Dashboard Stats
- Template Inheritance with Base Layout

---

## 📸 Screenshots

> _Coming soon_

---

## 👩‍💻 Author

**Sakshi**
[GitHub](https://github.com/Sakshic29)
