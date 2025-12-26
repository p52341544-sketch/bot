from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from states import OrderState
from keyboards_user import admin_done_menu, review_menu
from config import ORDERS_CHAT_ID

router = Router()


# ---------- чек от клиента ----------
@router.message(OrderState.wait_receipt, F.photo)
async def receive_receipt(message: Message, state: FSMContext):
    data = await state.get_data()

    text = (
        f"🆕 <b>Новый заказ</b>\n\n"
        f"👤 @{data['target']}\n"
        f"⭐ {data['amount']} Stars\n"
        f"💰 {data['price']} BYN\n"
        f"🆔 Заказ: {data['order_id']}"
    )

    sent = await message.bot.send_photo(
        chat_id=ORDERS_CHAT_ID,
        photo=message.photo[-1].file_id,
        caption=text,
        reply_markup=admin_done_menu(data["order_id"], message.from_user.id)
    )

    await state.update_data(admin_msg_id=sent.message_id)

    await message.delete()


# ---------- админ: начислено ----------
@router.callback_query(F.data.startswith("done:"))
async def order_done(callback: CallbackQuery):
    _, order_id, user_id = callback.data.split(":")
    user_id = int(user_id)

    # обновляем сообщение в группе
    await callback.message.edit_caption(
        caption=callback.message.caption + "\n\n✅ <b>Начислено</b>",
        reply_markup=None
    )

    # клиенту — РЕДАКТИРУЕМ его сообщение
    await callback.bot.send_message(
        chat_id=user_id,
        text=(
            "✅ <b>Ваш заказ выполнен!</b>\n\n"
            "Спасибо за покупку 💙"
        ),
        reply_markup=review_menu()
    )

    await callback.answer("Готово")
