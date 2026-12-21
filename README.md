# Jantri AI

Vedic kundli (real astronomy, Lahiri sidereal) + LLM "Baba Ji" reading. One Python service, one web page. Entertainment only.

## Run locally
    python -m venv .venv && .venv\Scripts\activate      (Mac/Linux: source .venv/bin/activate)
    pip install -r requirements-dev.txt
    copy .env.example .env        (then paste your free LLM key and model name)
    python -m pytest              (10 tests should pass)
    python -m uvicorn app.main:app --reload
Open http://localhost:8000

## Structure and SOLID
    app/
      domain/      models, constants, errors          (pure data, no logic)
      astro/       chart calculation + dasha + nakshatra
      llm/         client interface, OpenAI-compatible client, prompts, factory
      storage/     repository interface + in-memory implementation
      services/    ReadingService (orchestration)
      api/         routes + dependencies (composition root)
    static/        index.html, style.css, js/ (cities, api, render, main)
    tests/

| Principle | Where |
|---|---|
| Single responsibility | One job per module: dasha.py only dasha, prompts.py only prompts, render.js only DOM |
| Open/closed | New prompt section = add a `Section`; new storage = new class implementing `ReadingRepository` |
| Liskov | `UnconfiguredLLMClient` and `OpenAICompatibleClient` are interchangeable `LLMClient`s |
| Interface segregation | Small Protocols: `ChartCalculator`, `LLMClient`, `ReadingRepository` |
| Dependency inversion | `ReadingService` depends on those Protocols; concrete classes are wired only in `api/dependencies.py` |

## Deploy free on Render (check their current free-plan terms first)
1. Push this folder to a GitHub repo (`.env` is git-ignored; never commit keys).
2. Render > New > Web Service > connect repo.
   Build command: `pip install -r requirements.txt`
   Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
3. Environment: add LLM_BASE_URL, LLM_API_KEY, LLM_MODEL.
4. Free services sleep when idle; a free UptimeRobot ping to `/api/health` every 5 min keeps it awake.

## Notes
- Birth time unknown? Leave it empty: houses/lagna are skipped.
- Readings are stored in memory only (cleared on restart). Add a MongoDB repository later without touching the service.
