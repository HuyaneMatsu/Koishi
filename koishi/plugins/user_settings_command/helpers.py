__all__ = ()

from ...plugins_system.touhou_core_v2 import (
    get_touhou_character_names_like_from, produce_touhou_character_name, touhou_character_id_listing_resolves
)

from ..user_settings_core import (
    get_available_clients, user_settings_get, preferred_touhou_character_id_listing_data_iter
)

from .constants import PREFERRED_NOTHING_NAME_FOR_AUTO_COMPLETE


async def auto_complete_user_settings_preferred_client(client, interaction_event, value):
    """
    Auto completer for user setting preferred client.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    value : `None | str`
    
    Returns
    -------
    suggestions : `list<str>`
    """
    clients = get_available_clients(interaction_event.user)
    guild_id = interaction_event.guild_id
    client_names = [client.name_at(guild_id) for client in clients]
    if value is None:
        insert_unset = True
    
    else:
        value = value.casefold()
        client_names = [client_name for client_name in client_names if value in client_name.casefold()]
        insert_unset = value in PREFERRED_NOTHING_NAME_FOR_AUTO_COMPLETE
    
    client_names.sort()
    
    if insert_unset:
        client_names.insert(0, PREFERRED_NOTHING_NAME_FOR_AUTO_COMPLETE)
    
    return client_names


def get_user_settings_preferred_client(interaction_event, value):
    """
    Gets the preferred client for the given event.
    
    Parameters
    ----------
    interaction_event : ``InteractionEvent``
        The received interaction event.
    
    value : `str`
        The value provided by the user.
    
    Returns
    -------
    hit : `bool`
    client : `None | Client`
    """
    if not value:
        return True, None
    
    value = value.casefold()
    if value in PREFERRED_NOTHING_NAME_FOR_AUTO_COMPLETE:
        return True, None
    
    clients = get_available_clients(interaction_event.user)
    guild_id = interaction_event.guild_id
    for client_name, client in sorted((client.name_at(guild_id), client) for client in clients):
        if value in client_name.casefold():
            return True, client
    
    return False, None


async def auto_complete_touhou_character_name_for_users_user_settings_suggestions_get(user_id, value):
    """
    Gets auto complete suggestions from a user's user settings.
    
    Parameters
    ----------
    user_id : `int`
    value : `None | str`
    
    Returns
    -------
    suggestions : `None | list<str>`
    """
    user_settings = await user_settings_get(user_id)
    preferred_touhou_character_id_listing_data = user_settings.preferred_touhou_character_id_listing_data
    if preferred_touhou_character_id_listing_data is None:
        touhou_character_listing = None
    else:
        touhou_character_listing = touhou_character_id_listing_resolves([*
            preferred_touhou_character_id_listing_data_iter(preferred_touhou_character_id_listing_data)
        ])
    
    if touhou_character_listing is None:
        suggestions = None
    elif value is None:
        suggestions = [
            ''.join([*produce_touhou_character_name(touhou_character)])
            for touhou_character in touhou_character_listing
        ]
    else:
        suggestions = get_touhou_character_names_like_from(value, touhou_character_listing)
    
    return suggestions
