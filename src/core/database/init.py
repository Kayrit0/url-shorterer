from tortoise import Tortoise
from core.config import DB_PATH

async def init_tortoise():
    await Tortoise.init(
        db_url=DB_PATH,
        modules={'models': ['core.database.models']}
    )
    await Tortoise.generate_schemas()
    print("Tortoise initialized")