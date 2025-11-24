# TODO Django app (course homework)

This folder contains a minimal Django TODO app for the AI Dev Tools Zoomcamp homework.

## Quick setup (Windows Anaconda Prompt / PowerShell)

1. **Activate Conda environment**
```
conda activate ai-todo
```

2. **Install dependencies**
```
pip install --upgrade pip
pip install -r requirements.txt
```

3. **Create and apply migrations**
```
python manage.py makemigrations
python manage.py migrate
```

4. **Create admin user from .env (recommended)**

   a) Copy `.env.example` to `.env`:
   ```
   copy .env.example .env
   ```
   
   b) Edit `.env` and set your own admin credentials:
   ```
   ADMIN_USERNAME=your_username
   ADMIN_EMAIL=your_email@example.com
   ADMIN_PASSWORD=YourSecurePassword123!
   ```
   
   c) Run the setup script (reads from .env):
   ```
   python manage.py shell < .\scripts\create_admin.py
   ```

5. **Run tests**
```
python manage.py test todos -v 2
```

6. **Start the dev server**
```
python manage.py runserver
```

   Open http://127.0.0.1:8000/ for the app; admin at http://127.0.0.1:8000/admin/

## Alternative: Create admin interactively
```
python manage.py createsuperuser
```

## Files

- `todo_project/` - Django project settings and URLs
- `todos/` - app containing models, views, admin, tests
- `templates/` - `base.html` and `home.html`
- `scripts/create_admin.py` - Script to create admin user from `.env`
- `.env.example` - Template for environment variables (copy to `.env` and customize)

## Notes

- The `Todo` model is in `todos/models.py` and registered with the admin in `todos/admin.py`.
- Templates are configured via `TEMPLATES['DIRS']` in `todo_project/settings.py`.
- **Never commit `.env` to version control** — it contains sensitive credentials. Only commit `.env.example`.
