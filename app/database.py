import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/nutriplan")


class Database:
    client: AsyncIOMotorClient = None
    db = None

    @classmethod
    def init(cls):
        cls.client = AsyncIOMotorClient(MONGO_URI, serverSelectionTimeoutMS=5000)
        cls.db = cls.client.nutriplan

    @classmethod
    def get_db(cls):
        if cls.db is None:
            cls.init()
        return cls.db


def get_users_collection():
    return Database.get_db().users


def get_meal_plans_collection():
    return Database.get_db().meal_plans


def get_daily_logs_collection():
    return Database.get_db().daily_logs


# Backward-compatible module-level names using lazy property pattern
class _LazyCollection:
    def __init__(self, name):
        self._name = name

    def __getattr__(self, attr):
        return getattr(Database.get_db()[self._name], attr)


users_collection = _LazyCollection("users")
meal_plans_collection = _LazyCollection("meal_plans")
daily_logs_collection = _LazyCollection("daily_logs")
weekly_summaries_collection = _LazyCollection("weekly_summaries")


async def connect_db():
    try:
        Database.init()
        await Database.client.admin.command("ping")
        print("Connected to MongoDB")
    except Exception as e:
        print(f"MongoDB connection error: {e}")
        if Database.client is None:
            Database.init()


async def close_db():
    if Database.client:
        Database.client.close()
        print("MongoDB connection closed")
