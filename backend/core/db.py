from agno.db.mongo import MongoDb
from utils import param


def mongo_db(url: str, key: str):
    MONGO_COLLECTION = param.get_db_collection_name("mongo", key)
    db_user = MongoDb(
        db_url=url,
        db_name=MONGO_COLLECTION,
        session_collection="user_session",
    )
    return db_user
