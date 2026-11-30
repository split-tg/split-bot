from typing import Final

from aiogram import F, Router

from app.telegram.filters import MagicData

from . import deposit

router: Final[Router] = Router(name=__name__)
router.message.filter(MagicData(F.event_chat.id == F.config.common.admin_chat_id))
router.callback_query.filter(MagicData(F.event_chat.id == F.config.common.admin_chat_id))
router.pre_checkout_query.filter(
    MagicData(F.event_from_user.id == F.config.common.admin_chat_id),
)
router.include_routers(deposit.router)
