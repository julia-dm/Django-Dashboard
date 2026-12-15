# My personal dashboard (Django)

A small website just for me. After I log in, I see on one page:

- **a to-do list** – add a task with a priority and a deadline, check it when it's done, delete it. A late task is red.
- **a habit tracker** – my habits for the last 7 days. I click a square to check a day. 🔥 shows my streak (days in a row).
- **a calendar** – the tasks with a deadline are small dots on their day. ‹ › changes the month. A click on a day puts its date in the task form.

Made with Python 3.13, Django 5.2 and SQLite.

---

## How to install and run

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # then put your own SECRET_KEY in .env
python manage.py migrate
python manage.py createsuperuser   # my account (only the first time)
python manage.py runserver
```

Open http://127.0.0.1:8000/ and log in.

To make a new secret key:

```bash
python -c "from django.core.management.utils import get_random_secret_key as g; print(g())"
```

## Tests

```bash
python manage.py test
```

5 tests: the page is closed without login, a new task belongs to me, I can't delete the task of someone else, a habit is checked then unchecked, a habit can't be checked in the future.

---

## How the project works

### The path of a request (MVT)

```
browser  →  urls.py  →  views.py  →  template (.html)  →  browser
                           ↕
                  models.py + database
```

1. I open `/` in the browser.
2. `config/urls.py` and `dashboard/urls.py` find the view to call: `accueil`.
3. The view checks that I'm logged in (`@login_required`), takes my tasks and habits from the database and prepares the data.
4. The template `accueil.html` puts the data in the HTML (`{{ ... }}`).
5. The browser gets a normal HTML page.

### The files

```
django/
├── manage.py            run the commands (runserver, migrate, test...)
├── requirements.txt     the libraries to install
├── .env                 the secret key (NOT in Git)
├── .env.example         example of .env (in Git)
├── config/
│   ├── settings.py      settings of the whole site
│   └── urls.py          main addresses: /admin/, /comptes/ (login), / (my app)
└── dashboard/           my app
    ├── models.py        the tables: Tache, Habitude, Pointage
    ├── views.py         what each page does
    ├── urls.py          the addresses of my app
    ├── forms.py         the forms to add a task and a habit
    ├── admin.py         my tables in /admin/
    ├── tests.py         the 5 tests
    ├── migrations/      history of the changes of the database
    ├── static/dashboard/css/   base.css (menu, colors), accueil.css (the page)
    └── templates/
        ├── registration/login.html     login page
        └── dashboard/
            ├── base.html               menu, used by all pages
            ├── accueil.html            the dashboard page
            └── partials/               the 3 blocks of the page
                ├── taches.html
                ├── habitudes.html
                └── calendrier.html
```

### The database

| Table | What it saves | Link |
|---|---|---|
| `Tache` | title, priority (1–3), deadline, done or not | one user has many tasks |
| `Habitude` | name, emoji, color | one user has many habits |
| `Pointage` | one date = "this habit was done this day" | one habit has many checks |

The users table (`auth_user`) is made by Django.

### The views (`views.py`)

| View | Address | What it does |
|---|---|---|
| `accueil` | `/` | prepares everything for the page: habits of the 7 days, the calendar, the forms |
| `tache_ajouter` | `/tache/ajouter/` | saves a new task with my user |
| `tache_basculer` | `/tache/5/basculer/` | done ↔ not done |
| `tache_supprimer` | `/tache/5/supprimer/` | deletes a task |
| `habitude_ajouter` | `/habitude/ajouter/` | saves a new habit |
| `habitude_pointer` | `/habitude/5/pointer/` | checks a day, or unchecks it |
| `habitude_supprimer` | `/habitude/5/supprimer/` | deletes a habit |

All the views that change data only accept **POST** and go back to the dashboard with `redirect`, so a refresh (F5) doesn't send the form again.

### Security

- **Login**: every view has `@login_required`. There is no sign up page, my account is made with `createsuperuser`.
- **My data only**: every query uses `user=request.user`. `get_object_or_404(Tache, pk=pk, user=request.user)` gives a 404 for the task of someone else.
- **CSRF**: every form has `{% csrf_token %}`.
- **Form checks**: the `ModelForm` checks the fields. A habit can only be checked for the last 7 days.
- **Secret key**: in `.env`, read with `python-dotenv`, and `.env` is in `.gitignore`.
