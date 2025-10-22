# Real-State-Price-ML

Small demo app to predict Bangalore home prices.

Server (Flask) lives in `server/`. Frontend static files are in `client/`.

Quick start (Windows PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r server\requirements.txt
python server\server.py
```

Server exposes the API under `/api/`:
- GET /api/get_location_names -> returns JSON { locations: [...] }
- POST /api/predict_home_price -> accepts JSON or form-data with fields `total_sqft`, `location`, `bhk`, `bath` and returns `{ estimated_price: <number> }`

Notes:
- Model artifacts are in `server/artifacts/` (pickled model). Only load trusted model files - pickle can execute code.
- The client `client/app.js` calls `/api/*` endpoints so the Flask server now exposes those routes.

If you want, I can:
- Add a small script to serve the `client/` directory (static) from Flask so you can open `http://127.0.0.1:5000/` and the UI will work without needing a separate static server.
- Pin exact package versions in `requirements.txt` after you tell me which scikit-learn version the pickle requires.
