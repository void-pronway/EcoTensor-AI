# EcoTensor AI FastAPI Adapter

This directory adds a browser-facing API without changing the existing EcoTensor AI core, services, simulator, Streamlit dashboard, or tests.

## Run from the repository root

```bash
python -m pip install -r backend/api/requirements.txt
uvicorn backend.api.main:app --reload --host 127.0.0.1 --port 8000
```

Open the interactive API documentation at `http://127.0.0.1:8000/docs`.

## Main endpoints

- `GET /api/health`
- `GET /api/cluster?update=true`
- `GET /api/telemetry/history`
- `GET /api/workloads`
- `POST /api/decisions/analyze`
- `POST /api/decisions/operator-action`
- `GET /api/impact`
- `GET /api/history`
- `GET /api/settings`
- `PUT /api/settings/mode`
- `POST /api/demo/reset`

The API stays in simulation mode and does not control physical GPUs.
