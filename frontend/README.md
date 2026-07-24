# EcoTensor AI Frontend

A production-style Next.js operator experience for the existing EcoTensor AI simulation and decision engine.

## Technology

- Next.js App Router + TypeScript
- Tailwind CSS
- TanStack Query
- Recharts
- Motion
- Lucide icons

## Run

1. Start the FastAPI adapter from the repository root:

```bash
python -m pip install -r backend/api/requirements.txt
uvicorn backend.api.main:app --reload --host 127.0.0.1 --port 8000
```

2. In another terminal:

```bash
cd frontend
npm install
copy .env.example .env.local
npm run dev
```

On macOS or Linux, replace `copy` with `cp`.

3. Open `http://localhost:3000`.

The frontend remains in simulation mode and does not control physical GPUs.
