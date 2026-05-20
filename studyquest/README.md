# StudyQuest AI — Django Edition

Gamified learning platform powered by Django.

## Setup

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000

## Admin Panel

```bash
python manage.py createsuperuser
# then visit http://127.0.0.1:8000/admin/
```

## Architecture

- **Frontend**: Original HTML/CSS/JS (unchanged visual design)
- **Backend**: Django with SQLite (auto-upgradeable to PostgreSQL)
- **State sync**: `django_sync.js` intercepts `saveState()` and POSTs to `/api/save-state/`
- **Session-based**: Each browser session gets its own `PlayerState` row

## API Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/` | Main app |
| POST | `/api/save-state/` | Save player state |
| GET | `/api/load-state/` | Load player state |
| GET | `/admin/` | Django admin panel |
