from common_utils.config import HOST,PORT,USER,PASSWORD,DATABASE

def get_db_config():

    return {
        "host": HOST,
        "port": PORT,
        "user": USER,
        "password": PASSWORD,
        "database": DATABASE
    }