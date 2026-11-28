# Architecture

- `app.py`: Streamlit UI and page navigation. The original interview workflow remains present.
- `modules/database.py`: existing interview SQLite persistence.
- `modules/accounts.py`: account and organization tables, password hashing, memberships, custom rubrics.
- `modules/universal_evaluator.py`: Gemini provider boundary, structured JSON validation, N/A-aware weighted scoring, transient-model fallback.
- `modules/rubrics.py`: versioned built-in rubrics and custom rubric validation.
- `modules/evaluation_repository.py`: personal and organization-scoped evaluation persistence.
- `modules/reports.py`: PDF report generation.

The evaluation total is `sum(score_i * weight_i) / sum(weight_i for applicable dimensions)`. N/A dimensions do not contribute. A missing concept that the task requires is not N/A: it should receive a low score and be explained.
