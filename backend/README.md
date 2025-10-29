# IoT Gateway Backend

This backend is a small FastAPI application that provides a Thingspeak-like API for ingesting IoT sensor data and retrieving it. Data is stored in Google Firestore.

Features
- Create/list channels
- Add/list fields per channel
- Ingest data via POST /update (form-data similar to ThingSpeak)
- Retrieve feeds and latest datapoint

Environment
- Set FIREBASE_CREDENTIALS to the path of your Firebase service account JSON (for local/dev). In GCP environments (Cloud Run) the default service account will be used.
- Optionally set FIRESTORE_PROJECT to your GCP project id.

Quick start (local)
1. Create a virtualenv and install dependencies:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Set env var and run:

```powershell
$env:FIREBASE_CREDENTIALS = "C:\path\to\serviceAccount.json"
uvicorn app.main:app --reload
```

See `deploy_commands.md` for deployment guidance to Google Cloud / Firebase Hosting.
