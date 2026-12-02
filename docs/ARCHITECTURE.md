# INTERVISION architecture

Streamlit is the primary application and navigation shell. Existing evaluator, account, report and SQLite modules are retained. Feature modules provide isolated services. Gemini evaluation is called through the existing universal evaluator. The optional FastAPI service is separate and is not required to run Streamlit.
