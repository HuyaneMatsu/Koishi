__all__ = ()

from hata import create_button, create_media_gallery, create_row, create_text_display

from config import FLANDRE_ID

from ..user_settings_core import USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_DAILY_REMINDER
from ..user_settings_command import CUSTOM_ID_USER_SETTINGS_NOTIFICATION_FLAG_CHANGE_BUILDER


IMAGE_URL_ORIN_POKE = 'https://cdn.discordapp.com/attachments/568837922288173058/1211958360107257856/orin-poke-0000.png'
IMAGE_URL_FLANDRE_HAPPY = 'https://cdn.discordapp.com/attachments/568837922288173058/1213514905093804213/flandre-happy-0000.png'


def build_notification_components(preferred_client_id, add_disable_notifications_button):
    """
    Builds daily reminder notification components.
    
    Parameters
    ----------
    preferred_client_id : `int`
        The notifier client's identifier to select style for.
    
    add_disable_notifications_button : `int`
    
    Returns
    -------
    components : ``list<Component>``
    """
    components = []
    
    # Description
    
    if preferred_client_id == FLANDRE_ID:
        description = 'Onee-sama, did you forget your daily?'
    else:
        description = 'Hey mister, did you forget your daily?'
    
    components.append(create_text_display(description))
    
    # Image
    
    if preferred_client_id == FLANDRE_ID:
        image_url = IMAGE_URL_FLANDRE_HAPPY
    else:
        image_url = IMAGE_URL_ORIN_POKE
    
    components.append(create_media_gallery(image_url),)
    
    if add_disable_notifications_button:
        if preferred_client_id == FLANDRE_ID:
            label = 'Go back to your basement!!'
        else:
            label = 'I don\'t want notifs, nya!!'
        
        components.append(create_row(
            create_button(
                label,
                custom_id = CUSTOM_ID_USER_SETTINGS_NOTIFICATION_FLAG_CHANGE_BUILDER(
                    USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_DAILY_REMINDER,
                    0,
                ),
            ),
        ))
    
    return components
