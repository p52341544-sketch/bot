from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


# ---------- ГЛАВНОЕ МЕНЮ ----------
def main_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⭐ Telegram Stars", callback_data="stars")],
        [InlineKeyboardButton(text="👑 Telegram Premium", callback_data="premium")]
    ])


# ---------- ПАКИ ЗВЁЗД (ОСНОВНОЕ) ----------
def stars_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⭐ 100 звёзд — 5.5 BYN", callback_data="stars_100")],
        [InlineKeyboardButton(text="⭐ 500 звёзд — 25 BYN", callback_data="stars_500")],
        [InlineKeyboardButton(text="✏ Ввести своё количество", callback_data="stars_custom")],
        [InlineKeyboardButton(text="⬅ Назад", callback_data="back_main")]
    ])


# 🔥 ВАЖНО: ЭТО ТО, ЧЕГО НЕ ХВАТАЛО
# handlers_user.py импортирует stars_amount_menu
def stars_amount_menu():
    return stars_menu()


# ---------- TELEGRAM PREMIUM ----------
def premium_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="👑 3 месяца — 45 BYN", callback_data="premium_3")],
        [InlineKeyboardButton(text="👑 6 месяцев — 60 BYN", callback_data="premium_6")],
        [InlineKeyboardButton(text="👑 12 месяцев — 90 BYN", callback_data="premium_12")],
        [InlineKeyboardButton(text="⬅ Назад", callback_data="back_main")]
    ])


# ---------- ВЫБОР USERNAME ----------
def username_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✅ Использовать мой @username", callback_data="username_my")],
        [InlineKeyboardButton(text="✏ Ввести другой username", callback_data="username_custom")],
        [InlineKeyboardButton(text="⬅ Назад", callback_data="back_main")]
    ])


# ---------- ВЫБОР ОПЛАТЫ ----------
def payment_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💳 Карта BYN", callback_data="pay_card")],
        [InlineKeyboardButton(text="⬅ Назад", callback_data="back_main")]
    ])


# ---------- КНОПКА НАЗАД ----------
def back_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⬅ Назад", callback_data="back_main")]
    ])


# ---------- АДМИН: НАЧИСЛЕНО ----------
def admin_done_menu(order_id: int, buyer_id: int):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="✅ Начислено",
            callback_data=f"done_{order_id}_{buyer_id}"
        )]
    ])


# ---------- ОТЗЫВ ----------
def review_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="⭐ Оставить отзыв",
            url="https://t.me/qwixrevieesvid2"
        )]
    ])
