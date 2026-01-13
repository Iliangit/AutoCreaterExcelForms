from contextlib import asynccontextmanager
import uvicorn
from aiogram import Bot, types, Dispatcher
from dotenv import load_dotenv
import os
from fastapi import FastAPI, Request

from routers.start import router as start_router

load_dotenv()
BOT_TOKEN = os.getenv('BOT_TOKEN')
dp = Dispatcher()
bot = Bot(BOT_TOKEN)

dp.include_router(start_router)

@asynccontextmanager
async def lifespan(app: FastAPI):


    await bot.set_webhook(
        url="https://ybg7c9-46-28-103-244.ru.tuna.am/webhook",
        drop_pending_updates=True
    )

    yield

    await bot.delete_webhook(drop_pending_updates=True)
    await bot.session.close()


app = FastAPI(lifespan=lifespan)


@app.post('/webhook')
async def webhook(request: Request):
    update_data = await request.json()

    update = types.Update(**update_data)
    await dp.feed_update(bot, update)

    return {"status": "ok"}



if __name__ == '__main__':
    uvicorn.run(app)