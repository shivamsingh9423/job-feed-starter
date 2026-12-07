# job-feed-starter

A small Python job feed backed by 325 fictional posts in `data/jobs.json`.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Run the API

```powershell
.\.venv\Scripts\python.exe -m uvicorn jobfeed.api:app --reload
```

The API is available at `http://127.0.0.1:8000/jobs`. For example:
`http://127.0.0.1:8000/jobs?city=Pune&q=analyst`

`fresher_only` defaults to `true`; set it to `false` to include all experience
levels. Interactive API documentation is available at `/docs`.

## Run tests

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```
