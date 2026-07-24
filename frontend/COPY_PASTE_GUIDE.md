# EcoTensor AI Full-Stack Copy/Paste Guide

The package preserves every original project file. Only these two areas are new:

```text
frontend/
backend/api/
```

## Safest option: use the complete packaged folder

1. Extract the ZIP.
2. Open the extracted `EcoTensor-AI` folder in VS Code.
3. Keep your original repository as a backup until you verify the new application.

## Add only the new folders to your existing repository

Assume:

- Extracted package: `C:\Users\YourName\Downloads\EcoTensor-AI-Fullstack\EcoTensor-AI`
- Existing repository: `E:\Documents\Hackathon\EcoTensor-AI`

Open PowerShell and run:

```powershell
$package = "C:\Users\YourName\Downloads\EcoTensor-AI-Fullstack\EcoTensor-AI"
$repo = "E:\Documents\Hackathon\EcoTensor-AI"

Copy-Item "$package\frontend" "$repo\frontend" -Recurse
Copy-Item "$package\backend\api" "$repo\backend\api" -Recurse
```

Do not copy over `backend/core`, `backend/services`, `backend/models`, `backend/simulator`, `dashboard`, or `tests` from another version of the repository.

## Start the API

From the repository root:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -r backend/api/requirements.txt
uvicorn backend.api.main:app --reload --host 127.0.0.1 --port 8000
```

Keep this terminal open. Verify:

```text
http://127.0.0.1:8000/docs
```

## Start the Next.js frontend

Open a second PowerShell terminal:

```powershell
cd E:\Documents\Hackathon\EcoTensor-AI\frontend
npm install
npm run dev
```

Open:

```text
http://localhost:3000
```

The frontend already defaults to `http://127.0.0.1:8000/api`. A custom `.env.local` is optional.

## Optional environment file

```powershell
Copy-Item .env.example .env.local
```

## Verify before Git commit

From the repository root:

```powershell
git status
git diff -- backend/api frontend
```

You should see only new files under:

```text
backend/api/
frontend/
```

Then:

```powershell
git add backend/api frontend
git commit -m "Add Next.js frontend and FastAPI adapter"
git push
```

## Stop the servers

Press `Ctrl + C` once in each terminal. Then deactivate Python:

```powershell
deactivate
```
