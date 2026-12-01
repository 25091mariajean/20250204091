# Step-by-step: Personal Portfolio Website with Django + MySQL

## What you need to install first
1. **Python 3.11+** – https://www.python.org (tick "Add Python to PATH").
2. **MySQL** – easiest is **XAMPP** (https://www.apachefriends.org). Open XAMPP and click **Start** on MySQL.
3. **VS Code** (to open and edit the code).

---

## STEP 1 – Create the database `db_portfolio`
Open phpMyAdmin (http://localhost/phpmyadmin) → SQL tab → run:
```sql
CREATE DATABASE db_portfolio CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

## STEP 2 – Open the project and make a virtual environment
Unzip `portfolio_project.zip`, open the folder in VS Code, open the Terminal and type:
```bash
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac / Linux
pip install -r requirements.txt
```
(This installs Django, mysqlclient = MySQL connector, and Pillow = for photos.)

## STEP 3 – Connect Django to MySQL
Open `config/settings.py` and look at `DATABASES`. It already uses `db_portfolio`.
Change `USER` and `PASSWORD` if your MySQL is different (XAMPP default: `root` with empty password).

## STEP 4 – Create the tables
```bash
python manage.py makemigrations
python manage.py migrate
```
Now refresh phpMyAdmin: you will see tables `portfolio_profile`, `portfolio_education`,
`portfolio_skill`, `portfolio_project`, `portfolio_experience`, `portfolio_contactmessage`.

## STEP 5 – Create the admin account
```bash
python manage.py createsuperuser
```
Type a username, email and password.

## STEP 6 – (Optional) add example data
```bash
python manage.py shell < sample_data.py
```

## STEP 7 – Run the website
```bash
python manage.py runserver
```
- Website: http://127.0.0.1:8000/
- Admin dashboard: http://127.0.0.1:8000/admin/

In the admin you can Login/Logout, edit your Profile (photo too), add/edit/delete
Education, Skills, Projects, Experience, and read visitor messages (Contact messages).

---

## How I built it (what each step was)

### 1. Created the project and app
```bash
django-admin startproject config .
python manage.py startapp portfolio
```
`config` = settings of the whole site. `portfolio` = our app with the pages.

### 2. Settings (`config/settings.py`)
- Added `'portfolio'` to `INSTALLED_APPS`.
- Changed `DATABASES` to MySQL `db_portfolio`.
- Added `MEDIA_URL` / `MEDIA_ROOT` so uploaded photos are saved in the `media/` folder.

### 3. Models = database tables (`portfolio/models.py`)
One class per table that the assignment asked for:
| Model | Fields |
|---|---|
| Profile | full name, photo, title, short intro, biography, birth date, birth place, email, phone, about me |
| Education | institution, level, start year, end year |
| Skill | name, level (%) |
| Project | name, description, photo, technologies, link |
| Experience | company, position, start date, end date, description |
| ContactMessage | name, email, subject, message, date, read/unread |

### 4. Admin dashboard (`portfolio/admin.py`)
Each model is registered with `@admin.register(...)`, so it shows in Django Admin
with add / edit / delete. Contact messages are read-only (you just read them).

### 5. Contact form (`portfolio/forms.py`)
A `ModelForm` based on ContactMessage, with Bootstrap classes (`form-control`).

### 6. View (`portfolio/views.py`)
The `home` view takes all data from the database and sends it to the page.
When a visitor clicks **Send Message**, it checks the form and saves it in MySQL.

### 7. URLs (`portfolio/urls.py` and `config/urls.py`)
`/` → home page, `/admin/` → admin dashboard, `/media/` → uploaded photos.

### 8. Templates (HTML5 + Bootstrap 5)
- `templates/portfolio/base.html` – the common layout (loads Bootstrap, fonts, CSS, JS).
- `templates/portfolio/index.html` – sections: Home, About Me, Education, Skills,
  Projects, Experience (only shows if you add some), Contact.
  It uses Django tags like `{{ profile.full_name }}` and `{% for skill in skills %}`.

### 9. CSS3 (`static/portfolio/style.css`)
Same retro red / cream / green colors as your old portfolio.
Bootstrap grid (`row`, `col-md-6`) makes it responsive on phones.

### 10. JavaScript (`static/portfolio/script.js`)
- Skill bars animate when you scroll to them.
- Mobile menu closes after clicking a link.
- Contact form warns if a field is empty.

---

## Common problems
- **`mysqlclient` won't install (Windows):** run `pip install pymysql`, then add at the top of
  `config/__init__.py`:
  ```python
  import pymysql
  pymysql.install_as_MySQLdb()
  ```
- **"Can't connect to MySQL":** MySQL is not started in XAMPP, or wrong password in settings.py.
- **Photo doesn't show:** upload it in Admin → Profile, and keep `DEBUG = True` while testing.
