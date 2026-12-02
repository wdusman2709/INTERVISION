# INTERVISION Intelligence

An AI-powered assessment, coding practice, interview preparation and learning platform. This build preserves the supplied evaluator, account, SQLite, interview and reporting foundations while adding a dark dashboard theme and modular feature areas.

## Quick start (Codespaces)
1. Extract this ZIP into your repository (review the merge instructions below first).
2. Install: `python -m pip install -r requirements.txt`
3. Add `GEMINI_API_KEY` to GitHub Codespaces Secrets (recommended), or create `.streamlit/secrets.toml` locally using the example. Never commit a real key.
4. Run: `python -m streamlit run app.py --server.address 0.0.0.0`
5. Test: `python -m pytest -q`

Create an account in the app, then sign in. Existing evaluator and interview flows remain available. New navigation includes Assessments, Coding Lab, Interview Studio, Learning Center, Reports, Security & Audit, and API & Integrations.

## Safe merge into an existing Codespace
Make a backup/commit first. Extract this package into a temporary folder, then copy its contents into `/workspaces/INTERVISION`, allowing overwrite only after reviewing changes. Do not replace your existing `data/intervision.db`; this package intentionally does not ship a database. Preserve your `.streamlit/secrets.toml` and never upload it.

## Notes
- Gemini evaluation requires a valid API key. Evaluation failures remain explicit; the app does not fabricate scores.
- Coding Lab performs syntax parsing only and never executes submitted code.
- FastAPI is optional: `pip install -r requirements-api.txt`, then `uvicorn api.main:app --host 0.0.0.0 --port 8000`.
- Voice/video interview features are intentionally deferred.
