# Crop Doctor – AI Crop Disease Detection Agent

One FastAPI app that serves both the web page and the analysis API.

## Setup (Windows PowerShell)
```
cd crop-ai-agent
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env      # then open .env and paste your Gemini key
uvicorn main:app --reload
```
Open http://127.0.0.1:8000

If PowerShell blocks activation, run once:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

## Phone test (same Wi-Fi)
`uvicorn main:app --host 0.0.0.0 --reload`, then open http://YOUR_LAPTOP_IP:8000

## Deploy (Render / Railway)
Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
Set GEMINI_API_KEY as an environment variable. Do not upload .env.
