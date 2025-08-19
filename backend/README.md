KBR Travel Planner MVP (Backend)

Quickstart:

1. Create and activate a virtualenv (optional but recommended).
2. Install dependencies:

```bash
pip install -r backend/requirements.txt
```

3. Run the server (auto reload):

```bash
uvicorn app.main:app --app-dir backend --host 0.0.0.0 --port 8000 --reload
```

4. Open http://localhost:8000

Seeded demo credentials:
- Email: admin@example.com
- Password: admin123

Main endpoints:
- Web pages: `/`, `/login`, `/register`, `/map`, `/itineraries`, `/forum/`
- API: `/api/poi/`, `/api/weather/?lat=..&lon=..`

Notes:
- SQLite database file: `backend/app/app.db` (auto-created)
- Sessions use an in-app secret; change `secret_key` in `app/main.py` for production
- This is a minimal MVP intended for extension (auth hardening, admin panel, validations)
