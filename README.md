# INTERVISION Intelligence

INTERVISION is a Streamlit platform for interview practice and universal AI assessment.

## Included
- Preserved role-based interview practice and question bank.
- Universal evaluation for general, academic, interview, writing and coding explanations.
- Applicable-dimension scoring: genuinely irrelevant dimensions are N/A and excluded from weighted totals; missing required content remains a low score.
- Dimension-level reasons, strengths, gaps, next steps and evidence.
- Personal evaluation history, score analytics, CSV exports and PDF reports.
- Local user accounts with salted PBKDF2 password hashes.
- Organization workspaces, invite codes, member lists, reusable assessment libraries and organization-specific custom rubrics.
- SQLite migrations/additive storage that preserves existing interview tables and question data.

## Setup
Python 3.11+ recommended.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```
Put your Gemini key in `.streamlit/secrets.toml`:

```toml
GEMINI_API_KEY = "YOUR_KEY"
```

Then run:

```bash
python -m streamlit run app.py
```

Create an account in the app. The first account is not automatically granted any global admin privileges; organization creators are workspace owners. Users can create an organization and share its invite code with members.

## Tests

```bash
python -m pytest -q
```

## Important deployment notes
This package is a complete local development build, not a security-certified multi-tenant SaaS. Before public production deployment, use managed authentication, HTTPS, rate limiting, secret management, backups, audit logging, authorization review, and a managed database. Organization invite codes should be shared privately. Do not commit `.streamlit/secrets.toml` or a live database.

## Upgrade an existing Codespace
Before replacing files, stop Streamlit and create a database backup:

```bash
cp data/intervision.db data/intervision.backup.$(date +%Y%m%d-%H%M%S).db
```

Extract this ZIP into the existing `/workspaces/INTERVISION` folder and allow code files to be replaced. The ZIP deliberately does not contain `data/intervision.db` or `.streamlit/secrets.toml`, so those existing files remain untouched. Then run `python3 -m pip install -r requirements.txt`, `python3 -m pytest -q`, and `python3 -m streamlit run app.py --server.address 0.0.0.0`.

## Data safety
The ZIP intentionally excludes `data/intervision.db` and all secrets. The existing `data/questions.json` and interview code are included. When run in an existing project, back up the database before upgrading; migrations are additive.
