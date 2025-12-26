from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext

from keyboards_user import (
    main_menu, stars_menu, premium_menu,
    username_menu, payment_menu
)
from states import OrderState

router = Router()


async def edit_main(bot, chat_id, msg_id, text, keyboard):
    await bot.edit_message_caption(
        chat_id=chat_id,
        message_id=msg_id,
        caption=text,
        reply_markup=keyboard,
        parse_mode="HTML"
    )


@router.callback_query(F.data == "product_stars")
async def product_stars(cb: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    await state.set_state(OrderState.choosing_stars_pack)

    await edit_main(
        cb.bot, cb.message.chat.id, data["main_msg_id"],
        "⭐ <b>Telegram Stars</b>\n\nВыберите пакет:",
        stars_menu()
    )


@router.callback_query(F.data.startswith("stars_"))
async def stars_pack(cb: CallbackQuery, state: FSMContext):
    pack = cb.data.split("_")[1]

    if pack == "custom":
        await state.set_state(OrderState.waiting_stars_amount)
        await cb.answer("Введите количество (минимум 50)")
        return

    amount = int(pack)
    price = round(amount * 0.055, 2)

    await state.update_data(product="stars", amount=amount, price=price)
    await state.set_state(OrderState.choosing_username)

    data = await state.get_data()
    await edit_main(
        cb.bot, cb.message.chat.id, data["main_msg_id"],
        f"⭐ Stars: <b>{amount}</b>\n💰 Цена: <b>{price} BYN</b>\n\nВыберите username:",
        username_menu()
    )


@router.message(OrderState.waiting_stars_amount)
async def custom_amount(message: Message, state: FSMContext):
    if not message.text.isdigit() or int(message.text) < 50:
        await message.delete()
        return

    amount = int(message.text)
    price = round(amount * 0.055, 2)

    await message.delete()
    await state.update_data(product="stars", amount=amount, price=price)
    await state.set_state(OrderState.choosing_username)

    data = await state.get_data()
    await edit_main(
        message.bot, message.chat.id, data["main_msg_id"],
        f"⭐ Stars: <b>{amount}</b>\n💰 Цена: <b>{price} BYN</b>\n\nВыберите username:",
        username_menu()
    )


@router.callback_query(F.data.startswith("premium_"))
async def premium(cb: CallbackQuery, state: FSMContext):
    months = int(cb.data.split("_")[1])
    price = {3: 45, 6: 60, 12: 90}[months]

    await state.update_data(product="premium", months=months, price=price)
    await state.set_state(OrderState.choosing_username)

    data = await state.get_data()
    await edit_main(
        cb.bot, cb.message.chat.id, data["main_msg_id"],
        f"👑 Premium <b>{months} мес.</b>\n💰 Цена: <b>{price} BYN</b>\n\nВыберите username:",
        username_menu()
    )


@router.callback_query(F.data == "use_my_username")
async def my_username(cb: CallbackQuery, state: FSMContext):
    await state.update_data(username=cb.from_user.username)
    await state.set_state(OrderState.choosing_payment)

    data = await state.get_data()
    await edit_main(
        cb.bot, cb.message.chat.id, data["main_msg_id"],
        f"👤 @{data['username']}\n💰 <b>{data['price']} BYN</b>\n\nВыберите способ оплаты:",
        payment_menu()
    )


@router.callback_query(F.data == "enter_username")
async def enter_username(cb: CallbackQuery, state: FSMContext):
    await state.set_state(OrderState.waiting_custom_username)
    await cb.answer("Введите username")


@router.message(OrderState.waiting_custom_username)
async def save_username(message: Message, state: FSMContext):
    username = message.text.replace("@", "")
    await message.delete()

    await state.update_data(username=username)
    await state.set_state(OrderState.choosing_payment)

    data = await state.get_data()
    await edit_main(
        message.bot, message.chat.id, data["main_msg_id"],
        f"👤 @{username}\n💰 <b>{data['price']} BYN</b>\n\nВыберите способ оплаты:",
        payment_menu()
    )
