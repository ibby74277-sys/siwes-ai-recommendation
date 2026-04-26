# 🎓 AI Web-Based System for SIWES & Job Recommendation

## 📌 Project Overview
A Django-based web application that uses constraint-aware AI matching to recommend SIWES placements and entry-level jobs to tertiary students. The system filters by ITF approval, location, and academic eligibility, then ranks opportunities using skill-overlap scoring with explainable output.

## 🛠 Tech Stack
- **Backend:** Django 5.0 + Python 3.10
- **Database:** SQLite
- **Frontend:** Django Templates + HTML/CSS
- **Deployment:** PythonAnywhere
- **AI Logic:** Rule-based filtering + skill matching

##  Quick Setup
```bash
pip install django
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
