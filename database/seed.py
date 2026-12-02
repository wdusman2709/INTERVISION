from modules.database import initialize_database
from modules.accounts import initialize_accounts
from modules.evaluation_repository import initialize_evaluation_storage
from modules.audit import initialize_audit
from modules.assessments import initialize_assessments
from config.settings import DATABASE_PATH

def seed():
    DATABASE_PATH.parent.mkdir(parents=True,exist_ok=True)
    initialize_database(); initialize_accounts(DATABASE_PATH); initialize_evaluation_storage(DATABASE_PATH)
    initialize_audit(DATABASE_PATH); initialize_assessments(DATABASE_PATH)
if __name__ == "__main__": seed(); print(f"Database ready: {DATABASE_PATH}")
