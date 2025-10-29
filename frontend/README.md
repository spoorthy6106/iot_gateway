# IoT Gateway Frontend (Streamlit)

This Streamlit app connects to the backend API and renders dynamic dashboards for channels and fields.

Run locally:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:STREAMLIT_SERVER_HEADLESS = "true"
streamlit run streamlit_app.py
```

Set the backend base URL in `.streamlit/secrets.toml` or via Streamlit secrets:

```toml
[default]
API_BASE = "http://localhost:8000"
```
