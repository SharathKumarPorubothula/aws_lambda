from common_utils.db_utils import get_db_config

def get_payment_token(data):

    db = get_db_config()

    return {
        "flag": True,
        "message": "Payment Token Generated",
        "db_host": db["host"]
    }