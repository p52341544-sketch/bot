from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def admin_order_menu(order_id: str):
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="✅ Подтвердить",
                callback_data=f"admin_ok:{order_id}"
            ),
            InlineKeyboardButton(
                text="❌ Отклонить",
                callback_data=f"admin_no:{order_id}"
            )
        ]
    ])
