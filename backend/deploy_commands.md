# Deployment and build commands

These are sample steps to deploy the backend and frontend. Adjust project IDs and resource names.

1) Prepare Firestore and service account
- Create a Firebase project or enable Firestore in your Google Cloud project.
- Create a service account with "Cloud Firestore Owner" role and download the JSON file.

2) Deploy backend to Cloud Run (recommended)
- Build and push Docker image (replace PROJECT_ID and REGION):

```powershell
gcloud builds submit --tag gcr.io/PROJECT_ID/iot-gateway-backend
gcloud run deploy iot-gateway-backend --image gcr.io/PROJECT_ID/iot-gateway-backend --region=REGION --platform=managed --allow-unauthenticated --set-env-vars FIRESTORE_PROJECT=PROJECT_ID
```

Set the service account or attach IAM as needed; Cloud Run will use default credentials so you might not need to pass `FIREBASE_CREDENTIALS`.

3) Deploy frontend to Firebase Hosting (optional)
- Build static assets of frontend if you convert to static; alternatively serve Streamlit separately.

4) Local testing
- Start backend locally:

```powershell
$env:FIREBASE_CREDENTIALS = "C:\path\to\serviceAccount.json"
uvicorn app.main:app --reload
```

5) Set environment variables for production
- In Cloud Run, set FIRESTORE_PROJECT. If using a custom service account, set FIREBASE_CREDENTIALS to point to the mounted secret path.
