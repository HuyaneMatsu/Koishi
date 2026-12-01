__all__ = ()

from hata import ClientUserBase
from hata.ext.slash import P

from ...plugins_system.touhou_core_v2 import auto_complete_touhou_character_name

from ..user_settings_core import (
    USER_SETTINGS_FEATURE_FLAG_PAIRS, USER_SETTINGS_NOTIFICATION_FLAG_PAIRS, USER_SETTINGS_PREFERRED_IMAGE_SOURCE_PAIRS
)

from .helpers import (
    auto_complete_touhou_character_name_for_users_user_settings_suggestions_get,
    auto_complete_user_settings_preferred_client
)


async def auto_complete_touhou_character_name_preference_remove_other(client, interaction_event, value):
    """
    Auto completes touhou character names for removal.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    value : `None | str`
    
    Returns
    -------
    suggestions : `None | list<str>`
    """
    if not client.is_owner(interaction_event.user):
        return
    
    user_id = interaction_event.get_value_of('touhou-character-preference-add', 'user')
    if user_id is None:
        return
    
    try:
        user_id = int(user_id)
    except ValueError:
        pass
    
    return await auto_complete_touhou_character_name_for_users_user_settings_suggestions_get(
        user_id, value
    )


async def auto_complete_touhou_character_name_preference_remove_self(client, interaction_event, value):
    """
    Auto completes touhou character names for removal.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    value : `None | str`
    
    Returns
    -------
    suggestions : `None | list<str>`
    """
    return await auto_complete_touhou_character_name_for_users_user_settings_suggestions_get(
        interaction_event.user_id, value
    )


PARAMETER_WHOM = P(ClientUserBase, 'Whom?')
PARAMETER_FEATURE_TYPE = P(
    [(name, shift) for shift, name in USER_SETTINGS_FEATURE_FLAG_PAIRS],
    'Select the feature to change.',
)
PARAMETER_NOTIFICATION_TYPE = P(
    [(name, shift) for shift, name in USER_SETTINGS_NOTIFICATION_FLAG_PAIRS],
    'Select the notification to change.',
)
PARAMETER_BIT_NEW = (bool, 'Whether it should be enabled.', 'enabled')
PARAMETER_PREFERRED_CLIENT_NAME = P(
    str,
    'Select a client.',
    'client',
    autocomplete = auto_complete_user_settings_preferred_client,
)
PARAMETER_USER_SETTINGS_PREFERRED_IMAGE_SOURCE = P(
    [(name, value) for value, name in USER_SETTINGS_PREFERRED_IMAGE_SOURCE_PAIRS],
    'Select an image source.',
    'source',
)
PARAMETER_PREFERRED_TOUHOU_CHARACTER_ADD = P(
    str,
    'Select a touhou character.',
    autocomplete = auto_complete_touhou_character_name,
)
PARAMETER_PREFERRED_TOUHOU_CHARACTER_REMOVE_OTHER = P(
    str,
    'Select a touhou character.',
    autocomplete = auto_complete_touhou_character_name_preference_remove_other,
)
PARAMETER_PREFERRED_TOUHOU_CHARACTER_REMOVE_SELF = P(
    str,
    'Select a touhou character.',
    autocomplete = auto_complete_touhou_character_name_preference_remove_self,
)
