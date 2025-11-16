import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    CallbackQuery,
)
from aiogram.client.default import DefaultBotProperties

from config import TELEGRAM_BOT_TOKEN, MANAGER_CHAT_ID
from bitrix import bitrix


bot = Bot(
    token=TELEGRAM_BOT_TOKEN,
    default=DefaultBotProperties(parse_mode="Markdown")
)
dp = Dispatcher()


def format_lead(lead):
    title = lead.get("TITLE") or lead.get("NAME")
    phone = ""
    if lead.get("PHONE"):
        phone = lead["PHONE"][0].get("VALUE", "")

    return (
        f"*Lead #{lead['ID']}*\n"
        f"Name: {title}\n"
        f"Phone: `{phone}`\n"
        f"Created: {lead.get('DATE_CREATE')}"
    )


@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    await message.answer("Hello! Use /check to get expired leads.")


@dp.message(Command("check"))
async def check_cmd(message: types.Message):
    chat_id = MANAGER_CHAT_ID or message.chat.id

    await bot.send_message(chat_id, "Checking leads...")

    leads = bitrix.get_expired_leads()
    if not leads:
        await bot.send_message(chat_id, "No expired leads ✓")
        return

    await bot.send_message(chat_id, f"Expired leads found: {len(leads)}")

    for lead in leads:
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(text="✅ Called", callback_data=f"{lead['ID']}:called"),
                    InlineKeyboardButton(text="💬 Wrote", callback_data=f"{lead['ID']}:wrote"),
                ],
                [
                    InlineKeyboardButton(text="⏳ Postpone 2 hours", callback_data=f"{lead['ID']}:postpone"),
                ],
            ]
        )

        await bot.send_message(
            chat_id,
            format_lead(lead),
            reply_markup=keyboard,
        )


@dp.callback_query()
async def button_handler(callback: CallbackQuery):
    lead_id, action = callback.data.split(":")

    if action == "called":
        bitrix.add_comment(int(lead_id), "manager called")
        await callback.message.edit_text(f"Lead #{lead_id}: marked as Called ✓")

    elif action == "wrote":
        bitrix.add_comment(int(lead_id), "manager wrote")
        await callback.message.edit_text(f"Lead #{lead_id}: marked as Wrote 💬")

    elif action == "postpone":
        bitrix.postpone_task(int(lead_id))
        await callback.message.edit_text(f"Lead #{lead_id}: postponed for 2 hours ⏳")

    await callback.answer()


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
