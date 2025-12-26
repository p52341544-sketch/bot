from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, FSInputFile
from aiogram.fsm.context import FSMContext
from states import OrderState
from keyboards_user import (
    main_menu,
    stars_amount_menu,
    target_menu,
    back_menu
)
import uuid

router = Router()

BANNER = FSInputFile("shop.png")


# ===================== /start =====================
@router.message(F.text == "/start")
async def start(message: Message, state: FSMContext):
    await state.clear()
    msg = await message.answer_photo(
        photo=BANNER,
        caption="🛍 <b>BEL SHOP</b>\n\nВыберите товар:",
        reply_markup=main_menu()
    )
    await state.update_data(main_msg_id=msg.message_id)


# ===================== STARS =====================
@router.callback_query(F.data == "product_stars")
async def product_stars(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.set_state(OrderState.choose_amount)

    await callback.message.edit_caption(
        caption=(
            "⭐ <b>Telegram Stars</b>\n\n"
            "💰 <b>100 ⭐ = 5.5 BYN</b>\n"
            "Минимум: <b>50 ⭐</b>\n\n"
            "Выберите пакет или своё количество:"
        ),
        reply_markup=stars_amount_menu()
    )


# ---------- готовые паки ----------
@router.callback_query(F.data.startswith("stars_") & ~F.data.endswith("custom"))
async def stars_pack(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    amount = int(callback.data.split("_")[1])
    price = round(amount * 0.055, 2)

    await state.update_data(amount=amount, price=price)
    await state.set_state(OrderState.choose_target)

    await callback.message.edit_caption(
        caption=(
            "⭐ <b>Telegram Stars</b>\n\n"
            f"Количество: <b>{amount} ⭐</b>\n"
            f"Цена: <b>{price} BYN</b>\n\n"
            "Кому начислить?"
        ),
        reply_markup=target_menu()
    )


# ---------- своё количество ----------
@router.callback_query(F.data == "stars_custom")
async def stars_custom(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.set_state(OrderState.enter_amount)

    await callback.message.edit_caption(
        caption="✍️ Введите количество Stars (минимум 50):",
        reply_markup=back_menu("product_stars")
    )


@router.message(OrderState.enter_amount)
async def enter_amount(message: Message, state: FSMContext):
    if not message.text.isdigit():
        return await message.answer("❌ Введите число")

    amount = int(message.text)
    if amount < 50:
        return await message.answer("❌ Минимум 50 ⭐")

    price = round(amount * 0.055, 2)

    await state.update_data(amount=amount, price=price)
    await state.set_state(OrderState.choose_target)

    data = await state.get_data()
    await message.bot.edit_message_caption(
        chat_id=message.chat.id,
        message_id=data["main_msg_id"],
        caption=(
            "⭐ <b>Telegram Stars</b>\n\n"
            f"Количество: <b>{amount} ⭐</b>\n"
            f"Цена: <b>{price} BYN</b>\n\n"
            "Кому начислить?"
        ),
        reply_markup=target_menu()
    )

    await message.delete()


# ===================== TARGET =====================
@router.callback_query(F.data == "target_self")
async def target_self(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    data = await state.get_data()

    buyer = callback.from_user.username or callback.from_user.id
    order_id = uuid.uuid4().hex[:6]

    await state.update_data(target=buyer, order_id=order_id)
    await state.set_state(OrderState.wait_receipt)

    await callback.message.edit_caption(
        caption=(
            f"📦 <b>Заказ #{order_id}</b>\n\n"
            f"👤 Получатель: @{buyer}\n"
            f"⭐ Количество: <b>{data['amount']}</b>\n"
            f"💰 Сумма: <b>{data['price']} BYN</b>\n\n"
            "💳 <b>Оплата картой:</b>\n"
            "<code>9112380058148646</code>\n\n"
            "📸 После оплаты отправьте <b>фото чека</b>"
        ),
        reply_markup=None
    )


@router.callback_query(F.data == "target_other")
async def target_other(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.set_state(OrderState.enter_username)

    await callback.message.edit_caption(
        caption="👤 Введите <b>@username</b> получателя:",
        reply_markup=back_menu("product_stars")
    )


@router.message(OrderState.enter_username)
async def enter_username(message: Message, state: FSMContext):
    username = message.text.replace("@", "").strip()
    if not username:
        return await message.answer("❌ Неверный username")

    data = await state.get_data()
    order_id = uuid.uuid4().hex[:6]

    await state.update_data(target=username, order_id=order_id)
    await state.set_state(OrderState.wait_receipt)

    await message.bot.edit_message_caption(
        chat_id=message.chat.id,
        message_id=data["main_msg_id"],
        caption=(
            f"📦 <b>Заказ #{order_id}</b>\n\n"
            f"👤 Получатель: @{username}\n"
            f"⭐ Количество: <b>{data['amount']}</b>\n"
            f"💰 Сумма: <b>{data['price']} BYN</b>\n\n"
            "💳 <b>Оплата картой:</b>\n"
            "<code>9112380058148646</code>\n\n"
            "📸 После оплаты отправьте <b>фото чека</b>"
        ),
        reply_markup=None
    )

    await message.delete()
