from aiogram.fsm.state import State, StatesGroup


class OrderState(StatesGroup):
    # выбор товара
    choosing_product = State()

    # звёзды
    choosing_stars_pack = State()
    entering_custom_amount = State()

    # username
    choosing_username = State()
    entering_username = State()

    # оплата
    choosing_payment = State()
    waiting_card_check = State()
