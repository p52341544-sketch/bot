import aiohttp
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from config import CRYPTOBOT_TOKEN


API_URL = "https://pay.crypt.bot/api"


async def create_invoice(amount_usd: float) -> InlineKeyboardMarkup:
    """
    Создаёт инвойс CryptoBot и возвращает кнопку оплаты
    """

    headers = {
        "Crypto-Pay-API-Token": CRYPTOBOT_TOKEN
    }

    payload = {
        "asset": "USDT",
        "amount": amount_usd,
        "description": "Оплата заказа BEL SHOP"
    }

    async with aiohttp.ClientSession() as session:
        async with session.post(
            f"{API_URL}/createInvoice",
            json=payload,
            headers=headers
        ) as response:
            data = await response.json()

    if not data.get("ok"):
        raise Exception(f"CryptoBot error: {data}")

    pay_url = data["result"]["pay_url"]

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="💎 Оплатить CryptoBot",
                    url=pay_url
                )
            ]
        ]
    )
