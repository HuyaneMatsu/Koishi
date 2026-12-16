__all__ = ()

from hata import CLIENTS

from ...plugins_system.touhou_core_v2 import TOUHOU_CHARACTER_DATA_BASE, produce_touhou_character_name

from ..user_settings_core import (
    USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_BY,
    USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_ORDER, USER_SETTINGS_INVENTORY_SORT_BY_PARTS,
    USER_SETTINGS_INVENTORY_SORT_BY_VALUE_NONE, USER_SETTINGS_INVENTORY_SORT_ORDER_PARTS,
    USER_SETTINGS_INVENTORY_SORT_ORDER_VALUE_NONE, USER_SETTINGS_PREFERRED_IMAGE_SOURCE_NONE,
    USER_SETTINGS_PREFERRED_IMAGE_SOURCE_PAIRS, USER_SETTINGS_PREFERRED_TOUHOU_CHARACTER_LISTING_LENGTH_UPPER_THRESHOLD,
    inventory_configuration_data_iter, preferred_touhou_character_id_listing_data_iter
)

from .constants import PREFERRED_NOTHING_NAME


def _get_preferred_image_source_name_for_rendering(image_source):
    """
    Helper function to get preferred image source name.
    
    Parameters
    ----------
    image_source : `int`
    
    Returns
    -------
    name : `str`
    """
    # Overwrite value 0 from none to *none* when displaying.
    if image_source == USER_SETTINGS_PREFERRED_IMAGE_SOURCE_NONE:
        name = PREFERRED_NOTHING_NAME
    else:
        for value, name in USER_SETTINGS_PREFERRED_IMAGE_SOURCE_PAIRS:
            if value == image_source:
                break
        else:
            name = PREFERRED_NOTHING_NAME
    
    return name


def produce_flags_description(title, flags, pairs):
    """
    Produces notification settings descriptions.
    
    This function is an iterable generator.
    
    Parameters
    ----------
    title : `str`
    flags : `int`
    pairs : `tuple<(int, str)>`
    
    Yields
    ------
    part : `str`
    """
    yield '### '
    yield title
    yield '\n'
    
    field_added = False
    
    for shift, name in pairs:
        if field_added:
            yield '\n'
        else:
            field_added = True
        
        yield '- '
        yield name
        yield ': '
        yield ('true' if (flags >> shift) & 1 else 'false')


def _produce_touhou_character_id_listing(preferred_touhou_character_id_listing_data):
    """
    Produces touhou character id listing.
    
    Parameters
    ----------
    preferred_touhou_character_id_listing_data : `None | bytes`
    
    Yields
    ------
    part : `str`
    """
    if preferred_touhou_character_id_listing_data is None:
        yield PREFERRED_NOTHING_NAME
    else:
        yielded = False
        
        for touhou_character_id in preferred_touhou_character_id_listing_data_iter(
            preferred_touhou_character_id_listing_data
        ):
            if yielded:
                yield ', '
            else:
                yielded = True
            
            try:
                touhou_character = TOUHOU_CHARACTER_DATA_BASE.entries[touhou_character_id]
            except KeyError:
                yield 'Unknown'
            else:
                yield from produce_touhou_character_name(touhou_character)


def produce_preference_settings_description(user_settings, guild_id):
    """
    Produces preference settings descriptions.
    
    Parameters
    ----------
    user_settings : ``UserSettings``
    guild_id : `int`
    
    Yields
    ------
    part : `str`
    """
    yield '### Other preferences\n- preferred client: '
    preferred_client_id = user_settings.preferred_client_id
    if not preferred_client_id:
        name = PREFERRED_NOTHING_NAME
    else:
        try:
            preferred_client = CLIENTS[preferred_client_id]
        except KeyError:
            name = PREFERRED_NOTHING_NAME
        else:
            name = preferred_client.name_at(guild_id)
    yield name
    
    yield '\n- preferred image source: '
    yield _get_preferred_image_source_name_for_rendering(user_settings.preferred_image_source)
    
    yield '\n- preferred touhou characters: '
    yield from _produce_touhou_character_id_listing(user_settings.preferred_touhou_character_id_listing_data)


def produce_inventory_configuration_description(inventory_configuration_data):
    """
    Produces inventory configuration.
    
    Parameters
    ----------
    inventory_configuration_data : `None | bytes`
    
    Yields
    ------
    part : `str`
    """
    sort_by = USER_SETTINGS_INVENTORY_SORT_BY_VALUE_NONE
    sort_order = USER_SETTINGS_INVENTORY_SORT_ORDER_VALUE_NONE
    for configuration_identifier, configuration_value in inventory_configuration_data_iter(
        inventory_configuration_data
    ):
        if configuration_identifier == USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_BY:
            sort_by = configuration_value
            continue
        
        if configuration_identifier == USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_ORDER:
            sort_order = configuration_value
            continue
    
    yield '### Inventory configuration\n- sort by: '
    if not sort_by:
        name = PREFERRED_NOTHING_NAME
    else:
        for value, name in USER_SETTINGS_INVENTORY_SORT_BY_PARTS:
            if value == sort_by:
                break
        else:
            name = 'unknown'
    yield name
    
    
    yield '\n- sort order: '
    if not sort_order:
        name = PREFERRED_NOTHING_NAME
    else:
        for value, name in USER_SETTINGS_INVENTORY_SORT_ORDER_PARTS:
            if value == sort_order:
                break
        else:
            name = 'unknown'
    yield name
    

def produce_touhou_character_preference_add_description(
    touhou_character_id_listing_data_previous, touhou_character_id_listing_data_new
):
    """
    Produces touhou character preference add description.
    
    Parameters
    ----------
    touhou_character_id_listing_data_previous : `None | bytes`
    touhou_character_id_listing_data_new : `None | bytes`
    
    Yields
    ------
    part : `str`
    """
    yield 'Touhou character preference: '
    yield from _produce_touhou_character_id_listing(touhou_character_id_listing_data_previous)
    yield ' -> '
    yield from _produce_touhou_character_id_listing(touhou_character_id_listing_data_new)


def produce_touhou_character_preference_add_limit_description(length):
    """
    Produces touhou character preference add description for the scenario when there are too much touhou
    characters already added.
    
    Parameters
    ----------
    length : `int`
    
    Yields
    ------
    part : `str`
    """
    yield 'Cannot add more touhou character to the preference; '
    yield str(length)
    yield ' / '
    yield str(USER_SETTINGS_PREFERRED_TOUHOU_CHARACTER_LISTING_LENGTH_UPPER_THRESHOLD)
    yield '.'


def produce_flag_bit_modify_description(display_name, previous, new):
    """
    Produces option bit change description.
    
    Parameters
    ----------
    display_name : `str`
    previous : `int`
    new : `int`
    
    Yields
    ------
    part : `str`
    """
    yield display_name
    yield ': '
    yield ("true" if previous else "false")
    yield ' -> '
    yield ("true" if new else "false")


def produce_preferred_client_modify_description(previous_preferred_client, new_preferred_client, guild_id):
    """
    Produces preferred client modify description.
    
    Parameters
    ----------
    previous_preferred_client : ``None | ClientUserBase``
    new_preferred_client : ``None | ClientUserBase``
    guild_id : ;`int`
    
    Yields
    ------
    part : `str`
    """
    yield 'Preferred client: '
    yield (PREFERRED_NOTHING_NAME if previous_preferred_client is None else previous_preferred_client.name_at(guild_id))
    yield ' -> '
    yield (PREFERRED_NOTHING_NAME if new_preferred_client is None else new_preferred_client.name_at(guild_id))


def produce_preferred_image_source_modify_description(previous, new):
    """
    Produces preferred image source modify description.
    
    Parameters
    ----------
    previous : `int`
    new : `int`
    
    Yields
    ------
    part : `str`
    """
    yield 'Preferred image source: '
    yield _get_preferred_image_source_name_for_rendering(previous)
    yield ' -> '
    yield _get_preferred_image_source_name_for_rendering(new)
