__all__ = ()

from hata import create_text_display

from ..user_settings_core import USER_SETTINGS_NOTIFICATION_FLAG_PAIRS, USER_SETTINGS_FEATURE_FLAG_PAIRS

from .content_building import (
    produce_flags_description, produce_inventory_configuration_description, produce_preference_settings_description
)


def build_user_settings_components(user_settings, guild_id, allow_feature_flags):
    """
    Builds full user settings representation,
    
    Parameters
    ----------
    user_settings : ``UserSettings``
    guild_id : `int`
    allow_feature_flags : `bool`
    
    Returns
    -------
    components : ``list<Component>``
    """
    components = []
    
    if allow_feature_flags:
        components.append(create_text_display(''.join([*produce_flags_description(
            'Features', user_settings.feature_flags, USER_SETTINGS_FEATURE_FLAG_PAIRS
        )])))
    
    components.append(create_text_display(''.join([*produce_flags_description(
        'Notifications', user_settings.notification_flags, USER_SETTINGS_NOTIFICATION_FLAG_PAIRS
    )])))
    
    components.append(create_text_display(''.join([*produce_flags_description(
        'Notification acknowledgements',
        user_settings.notification_acknowledgement_flags,
        USER_SETTINGS_NOTIFICATION_FLAG_PAIRS
    )])))
    
    components.append(create_text_display(''.join([*produce_preference_settings_description(
        user_settings, guild_id
    )])))
    
    components.append(create_text_display(''.join([*produce_inventory_configuration_description(
        user_settings.inventory_configuration_data
    )])))
    
    return components
