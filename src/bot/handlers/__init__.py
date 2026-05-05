from aiogram import Router

from bot.handlers import menu, play, start, topup

router = Router(name="root")

# Order matters: menu/topup/start match plain text quickly; play owns BTN_PLAY
# and most callbacks. FSM-state handlers inside each router exclude main-menu
# button text, so menu buttons always escape any active FSM state.
router.include_router(start.router)
router.include_router(menu.router)
router.include_router(topup.router)
router.include_router(play.router)

__all__ = ["router"]
