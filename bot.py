import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.types import LabeledPrice, PreCheckoutQuery

# Имитация интеграции с ЮKassa
PAYMENT_TOKEN = "PROVIDER_TOKEN"
bot = Bot(token="BOT_TOKEN")
dp = Dispatcher()

@dp.message(F.text == "/buy")
async def buy_process(message: types.Message):
    """Выставление счета на оплату"""
    await bot.send_invoice(
        message.chat.id,
        title="Доступ к AI-модулю",
        description="Подписка на месяц использования бизнес-ассистента",
        provider_token=PAYMENT_TOKEN,
        currency="rub",
        prices=[LabeledPrice(label="Подписка", amount=150000)], # 1500.00 руб
        payload="month_subscription"
    )

@dp.pre_checkout_query()
async def process_pre_checkout(pre_checkout_query: PreCheckoutQuery):
    """Подтверждение готовности к оплате"""
    await bot.answer_pre_checkout_query(pre_checkout_query.id, ok=True)

@dp.message(F.successful_payment)
async def success_payment(message: types.Message):
    """Логика после успешной оплаты"""
    await message.answer("Оплата прошла успешно! Вам открыт доступ к закрытым функциям.")
