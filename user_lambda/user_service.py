from common_utils.db_utils import get_db_config

def create_user(data):

    db = get_db_config()

    return {
        "flag": True,
        "message": "User Created",
        "db_host": db["host"]
    }