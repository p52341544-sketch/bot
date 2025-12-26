from aiogram import Router, F
from aiogram.types import CallbackQuery

from database import get_order, update_status
from keyboards_user import review_menu

router = Router()


@router.callback_query(F.data.startswith("admin_confirm:"))
async def admin_confirm(callback: CallbackQuery):
    order_id = callback.data.split(":")[1]
    order = get_order(order_id)

    update_status(order_id, "CONFIRMED")

    await callback.bot.edit_message_text(
        chat_id=order["user_id"],
        message_id=order["main_msg_id"],
        text=callback.message.text + "\n\n✅ <b>Заказ подтверждён</b>",
        reply_markup=review_menu()
    )

    await callback.answer("Подтверждено")


@router.callback_query(F.data.startswith("admin_reject:"))
async def admin_reject(callback: CallbackQuery):
    order_id = callback.data.split(":")[1]
    order = get_order(order_id)

    update_status(order_id, "REJECTED")

    await callback.bot.edit_message_text(
        chat_id=order["user_id"],
        message_id=order["main_msg_id"],
        text=callback.message.text + "\n\n❌ <b>Заказ отклонён</b>"
    )

    await callback.answer("Отклонено")
