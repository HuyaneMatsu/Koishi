__all__ = ('adventure_action_notifier', 'adventure_return_notifier',)

from config import MARISA_MODE

from ...bot_utils.user_getter import get_user
from ...bot_utils.utils import send_embed_to

from .component_building import (
    build_adventure_action_notification_components, build_adventure_return_notification_components
)

try:
    from ..user_settings_core import (
        USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_ADVENTURE_ACTION, preferred_client_get_for_user, user_settings_get
    ) 
except ImportError:
    if not MARISA_MODE:
        raise
    
    from scarletio import copy_docs
    
    from ...bots import MAIN_CLIENT
    
    USER_SETTINGS_AVAILABLE = False
    USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_ADVENTURE_ACTION = 0

else:
    USER_SETTINGS_AVAILABLE = True


async def adventure_return_notifier(adventure):
    """
    Notifier for adventure arrival.
    
    This function is a coroutine.
    
    Parameters
    ----------
    adventure : ``Adventure``
        Completed adventure.
    """
    user_settings = await user_settings_get(adventure.user_id)
    user = await get_user(adventure.user_id)
    await send_embed_to(
        preferred_client_get_for_user(user, user_settings.preferred_client_id, None),
        user,
        None,
        build_adventure_return_notification_components(adventure),
    )


# Overwrite the function if user settings are not available.
if not USER_SETTINGS_AVAILABLE:
    @copy_docs(adventure_return_notifier)
    async def adventure_return_notifier(adventure):
        user = await get_user(adventure.user_id)
        await send_embed_to(
            MAIN_CLIENT,
            user,
            None,
            build_adventure_return_notification_components(adventure),
        )


async def adventure_action_notifier(adventure, adventure_action, inventory_total, inventory_exhausted):
    """
    Notifier for adventure arrival.
    
    This function is a coroutine.
    
    Parameters
    ----------
    adventure : ``Adventure``
    adventure_action : ``AdventureAction``
    inventory_total : `int`
    inventory_exhausted : `int`
    """
    user_settings = await user_settings_get(adventure.user_id)
    # adventure action is toggleable, so check whether the user has it turned on.
    if (user_settings.notification_flags >> USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_ADVENTURE_ACTION) & 1:
        user = await get_user(adventure.user_id)
        await send_embed_to(
            preferred_client_get_for_user(user, user_settings.preferred_client_id, None),
            user,
            None,
            build_adventure_action_notification_components(
                adventure, adventure_action, inventory_total, inventory_exhausted, 0
            ),
        )


# Overwrite the function if user settings are not available.
if not USER_SETTINGS_AVAILABLE:
    @copy_docs(adventure_action_notifier)
    async def adventure_action_notifier(adventure, adventure_action, inventory_total, inventory_exhausted):
        return
