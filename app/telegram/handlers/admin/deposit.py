from __future__ import annotations

from typing import Any, Final

from aiogram import F, Router
from aiogram.exceptions import TelegramBadRequest
from aiogram.filters import Command, CommandObject
from aiogram.types import LabeledPrice, Message, PreCheckoutQuery
from aiogram_i18n import I18nContext

STARS_CURRENCY: Final[str] = "XTR"
DEPOSIT_PAYLOAD: Final[str] = "admin_deposit"

router: Final[Router] = Router(name=__name__)


@router.message(Command("deposit"))
async def send_deposit_invoice(message: Message, command: CommandObject, i18n: I18nContext) -> Any:
    args: str = (command.args or "").strip()
    if not args.isdecimal() or int(args) < 1:
        return await message.answer(text=i18n.messages.admin.deposit.usage())
    try:
        return await message.answer_invoice(
            title=i18n.messages.admin.deposit.title(),
            description=i18n.messages.admin.deposit.description(count=int(args)),
            payload=DEPOSIT_PAYLOAD,
            currency=STARS_CURRENCY,
            prices=[LabeledPrice(label=i18n.messages.admin.deposit.title(), amount=int(args))],
        )
    except TelegramBadRequest as error:
        return await message.answer(text=i18n.messages.admin.deposit.failed(error=error.message))


@router.pre_checkout_query(F.invoice_payload == DEPOSIT_PAYLOAD)
async def confirm_deposit(query: PreCheckoutQuery) -> Any:
    return await query.answer(ok=True)


@router.message(F.successful_payment.invoice_payload == DEPOSIT_PAYLOAD)
async def deposit_succeeded(message: Message, i18n: I18nContext) -> Any:
    return await message.answer(
        text=i18n.messages.admin.deposit.success(count=message.successful_payment.total_amount),
    )
