from common_utils.db_utils import get_db_config

def generate_report(data):

    db = get_db_config()

    return {
        "flag": True,
        "message": "Report Generated",
        "db_host": db["host"]
    }