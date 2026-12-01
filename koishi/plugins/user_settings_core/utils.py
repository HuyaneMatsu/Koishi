__all__ = (
    'get_available_clients', 'preferred_client_get_for_user', 'preferred_client_get_in_channel',
    'get_preferred_image_source_weight_map', 'is_preferred_image_source_weight_map_valuable',
)


from hata import CLIENTS, Permission

from ...bots import FEATURE_CLIENTS, MAIN_CLIENT

from .constants import USER_SETTINGS_PREFERRED_IMAGE_SOURCE_NONE
from .queries import user_settings_get_many


PERMISSION_MASK_MESSAGING__DEFAULT = Permission().update_by_keys(
    send_messages = True,
)

PERMISSION_MASK_MESSAGING__THREAD = Permission().update_by_keys(
    send_messages_in_threads = True,
)


def get_available_clients(user):
    """
    Gets the available clients for the user.
    
    Parameters
    ----------
    user : ``ClientUserBase``
        The user to get the clients for.
    
    Returns
    -------
    clients : `set<Client>`
    """
    clients = set()
    for guild in user.iter_guilds():
        clients.update(guild.clients)
    
    return clients.intersection(FEATURE_CLIENTS.clients)


def preferred_client_get_for_user(user, preferred_client_id, default_client):
    """
    Gets the preferred client for the given user.
    
    Parameters
    ----------
    user : ``ClientUserBase``
        The user of whom to get their user settings of.
    
    preferred_client_id : `int`
        The client's identifier to get.
    
    default_client : ``None | Client``
        Client to return if no client is set.
    
    Returns
    -------
    client : ``Client``
    """
    if preferred_client_id:
        try:
            client = CLIENTS[preferred_client_id]
        except KeyError:
            pass
        else:
            return client
    
    if (default_client is not None):
        return default_client
    
    available_clients = get_available_clients(user)
    if available_clients:
        return next(iter(available_clients))
    
    return MAIN_CLIENT


def preferred_client_get_in_channel(channel, preferred_client_id, default_client, extra = 0):
    """
    Gets the preferred client for in the given channel.
    Only checks `preferred_client_id` and `default_client`, ignores others.
    
    Parameters
    ----------
    channel : ``Channel``
        Channel to check the client's permissions in.
    
    preferred_client_id : `int`
        The client's identifier to get.
    
    default_client : ``None | Client``
        Client to return if no client is set.
    
    extra : `int` = `0`, Optional
        Additional permissions to check for.
    
    Returns
    -------
    client : `None`, ``Client``
        Can return `None` only if `default_client` is `None`.
    """
    if not preferred_client_id:
        return default_client
    
    try:
        client = CLIENTS[preferred_client_id]
    except KeyError:
        return default_client
    
    if channel.is_in_group_thread():
        mask = PERMISSION_MASK_MESSAGING__THREAD
    else:
        mask = PERMISSION_MASK_MESSAGING__DEFAULT
    
    mask |= extra
    
    if channel.cached_permissions_for(client) & mask != mask:
        return default_client
    
    return client


async def get_preferred_image_source_weight_map(user_ids):
    """
    Gets an preferred image source weight table for the given users..
    
    Parameters
    ----------
    user_ids : `list<int>`
        User identifiers to get weights for.
    
    Returns
    -------
    preferred_image_source_weight_map : `dict<int, int>`
    """
    user_settings = await user_settings_get_many(user_ids)
    
    preferred_image_source_weight_map = {}
    for user_setting in user_settings:
        preferred_image_source = user_setting.preferred_image_source
        preferred_image_source_weight_map[preferred_image_source] = (
            preferred_image_source_weight_map.get(preferred_image_source, 0.0) + 1.0
        )
    
    return preferred_image_source_weight_map


def is_preferred_image_source_weight_map_valuable(preferred_image_source_weight_map):
    """
    Whether the information stored inside of the preferred image source wight map is valuable.
    
    Parameters
    ----------
    preferred_image_source_weight_map : `dict<int, int>`
        Weight map.
    
    Returns
    -------
    is_valuable : `int`
    """
    return (
        len(preferred_image_source_weight_map) -
        (USER_SETTINGS_PREFERRED_IMAGE_SOURCE_NONE in preferred_image_source_weight_map.keys())
    )
