__all__ = ()

from hata import create_button, create_row, create_text_display

from config import ORIN_ID

from ..user_settings_core import USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_ADVENTURE_RECOVERY_OVER
from ..user_settings_command import CUSTOM_ID_USER_SETTINGS_NOTIFICATION_FLAG_CHANGE_BUILDER


def build_notification_components(preferred_client_id, add_disable_notifications_button):
    """
    Builds daily reminder notification components.
    
    Parameters
    ----------
    preferred_client_id : `int`
    add_disable_notifications_button : `int`
    
    Returns
    -------
    components : ``list<Component>``
    """
    components = []
    
    # Description
    
    if preferred_client_id == ORIN_ID:
        description = (
            'I am pleased to inform you, that you are all well rested and ready to head out on a corpse voyage.\n'
            'We shall meet once again, when either your cart is full, or when cart is full of you.'
        )
    else:
        description = 'Hey mister, you look all recovered!'
    
    components.append(create_text_display(description))
    
    # Control
    
    if add_disable_notifications_button:
        if preferred_client_id == ORIN_ID:
            label = 'I do not deserve such notifications.'
        else:
            label = 'I don\'t want notifs, nya!!'
        
        components.append(create_row(
            create_button(
                label,
                custom_id = CUSTOM_ID_USER_SETTINGS_NOTIFICATION_FLAG_CHANGE_BUILDER(
                    USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_ADVENTURE_RECOVERY_OVER,
                    0,
                ),
            ),
        ))
    
    return components
