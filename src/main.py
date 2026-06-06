import logging
import random
import string
from http import HTTPStatus
from typing import Annotated

import uvicorn
from pydantic import AnyHttpUrl
from starlette.responses import RedirectResponse
from tortoise.contrib.fastapi import register_tortoise

from core.config import DB_PATH
from fastapi import FastAPI, Query, HTTPException

from core.database.models import Url

logger = logging.getLogger(__name__)

app = FastAPI()

register_tortoise(
    app,
    db_url=DB_PATH,
    modules={'models': ['core.database.models']},
    generate_schemas=True,
    add_exception_handlers=True,
)

@app.get('/{short_name}')
async def get_url(short_name: str):
    url = await Url.get_or_none(short=short_name)
    if url is None:
        logger.info(f"url no found. Short: {short_name}")
        raise HTTPException(404, "url not found")
    return RedirectResponse(url.long)


@app.post('/')
async def add_url(long_url: Annotated[AnyHttpUrl, Query(max_length=255)]):
    short = create_random_str()
    url = Url(long=long_url, short=short)
    try:
        await url.save()
    except Exception as e:
        logger.exception(e)
        raise HTTPException(500, "failed to save object")

    return short


@app.delete('/{short_name}')
async def delete_url(short_name: str):
    url = await Url.get_or_none(short=short_name)
    if url is None:
        raise HTTPException(404, "url not found")

    try:
        await url.delete()
    except Exception:
        raise HTTPException(500, "failed to delete object")

def create_random_str():
    return "".join(random.choices(string.ascii_letters, k=5))

if __name__ == '__main__':
    uvicorn.run('main:app', port=3000)