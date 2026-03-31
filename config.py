ADMIN_IDS = [1716549072]
TOKEN = "8326392672:AAEmwuDMcaz2ud4WADSSY-4JCNsxOsFtnBc"

DB_CONFIG = {
    "user": "postgres",
    "password": "muhammad",
    "database": "quiz_bot_db",
    "host": "localhost",
    "port" : 5432
}

def is_admin(user_id: int) -> bool:
    return user_id in ADMIN_IDS
