__all__ = ()

from ...bots import FEATURE_CLIENTS

from .custom_ids import CUSTOM_ID_USER_SETTINGS_NOTIFICATION_FLAG_CHANGE_PATTERN
from .shared import command_notification_settings_change_shared


@FEATURE_CLIENTS.interactions(custom_id = CUSTOM_ID_USER_SETTINGS_NOTIFICATION_FLAG_CHANGE_PATTERN)
async def handle_notification_flag_change_interactions(client, interaction_event, flag_shift, value):
    """
    Handles a notification flag change interaction.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    flag_shift : `str`
    value : `str`
    """
    try:
        flag_shift = int(flag_shift, 16)
        value = int(value, 16)
    except ValueError:
        return
    
    if value not in (0, 1):
        return
    
    await command_notification_settings_change_shared(
        client, interaction_event, interaction_event.user, flag_shift, value
    )
