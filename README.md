# 🎬 Netflix Clone — Django Project

A fully responsive Netflix-inspired streaming platform built with Django.

---

## 📁 Project Structure

```
netflix_clone/
├── manage.py
├── README.md
├── netflix_clone/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── streaming/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── fixtures/
    │   └── sample_movies.json
    ├── templatetags/
    │   ├── __init__.py
    │   └── streaming_extras.py
    ├── static/streaming/
    │   └── style.css
    └── templates/streaming/
        ├── base.html
        ├── home.html
        ├── login.html
        ├── register.html
        ├── movie_detail.html
        └── movie_list.html
```

---

## 🚀 Step-by-Step Setup

### Step 1 — Prerequisites

Make sure you have **Python 3.9+** installed.

```bash
python --version
```

---

### Step 2 — Create a Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

---

### Step 3 — Install Django

```bash
pip install django
```

Verify installation:
```bash
django-admin --version
```

---

### Step 4 — Place Project Files

Unzip/copy the `netflix_clone/` folder into your workspace.
Your directory should look like this:

```
your-workspace/
└── netflix_clone/        ← this folder
    ├── manage.py
    ├── netflix_clone/
    └── streaming/
```

---

### Step 5 — Apply Migrations

```bash
cd netflix_clone
python manage.py makemigrations
python manage.py migrate
```

Expected output:
```
Applying streaming.0001_initial... OK
```

---

### Step 6 — Load Sample Movie Data

```bash
python manage.py loaddata streaming/fixtures/sample_movies.json
```

This loads 8 sample movies across different genres.

---

### Step 7 — Create a Superuser (Admin Access)

```bash
python manage.py createsuperuser
```

Enter your desired username, email, and password when prompted.

---

### Step 8 — Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit: **http://127.0.0.1:8000**

---

## 🔑 Using the App

| URL | Description |
|-----|-------------|
| `http://127.0.0.1:8000/` | Home page (login required) |
| `http://127.0.0.1:8000/login/` | Sign in |
| `http://127.0.0.1:8000/register/` | Create account |
| `http://127.0.0.1:8000/movies/` | Browse all movies |
| `http://127.0.0.1:8000/movies/?genre=action` | Filter by genre |
| `http://127.0.0.1:8000/movie/1/` | Movie detail + video player |
| `http://127.0.0.1:8000/admin/` | Django admin panel |

---

## 🎛️ Admin Panel

1. Go to `http://127.0.0.1:8000/admin/`
2. Log in with your superuser credentials
3. Under **Streaming**, click **Movies → Add Movie**
4. Fill in:
   - **Title** — Movie name
   - **Description** — Short synopsis
   - **Release date** — e.g. `2024-06-15`
   - **Rating** — e.g. `8.5`
   - **Genre** — Choose from dropdown
   - **Video URL** — Direct `.mp4` URL or streaming URL
   - **Duration** — e.g. `2h 15m`
   - **Is featured** — ✅ Check to show in hero banner

---

## ✨ Features

- ✅ User registration and login/logout
- ✅ Netflix-style dark UI with red branding
- ✅ Responsive layout (desktop, tablet, mobile)
- ✅ Hero banner with featured movie
- ✅ Movies grouped by genre in horizontal rows
- ✅ Movie cards with hover overlay effect
- ✅ Video player on detail page
- ✅ "More Like This" related movies
- ✅ Add to My List (favorites) toggle
- ✅ Genre filter on movie listing page
- ✅ Sticky navbar with scroll effect
- ✅ Mobile hamburger menu
- ✅ Django Admin for content management

---

## 🎨 Responsive Breakpoints

| Breakpoint | Layout |
|------------|--------|
| > 900px | Full desktop with nav links |
| 600–900px | Tablet — hamburger menu |
| < 600px | Mobile — 2–3 column grid, compact hero |

---

## 🛠️ Customisation Tips

**Change the brand name:**
Edit `base.html` — find `NETFLIXCLONE` and replace with your brand.

**Add real movie thumbnails:**
Update the `thumbnail_url` field in the admin for each movie. Then update the `<img>` tags in `home.html` and `movie_list.html`.

**Production deployment:**
1. Set `DEBUG = False` in `settings.py`
2. Set a strong `SECRET_KEY`
3. Add your domain to `ALLOWED_HOSTS`
4. Run `python manage.py collectstatic`
5. Use Gunicorn + Nginx (or deploy to Railway/Heroku/Render)

---

## 📦 Dependencies

| Package | Version |
|---------|---------|
| Django | 4.x or 5.x |
| Python | 3.9+ |

No extra pip packages required — pure Django!
