__all__ = (
    'inventory_configuration_data_iter', 'inventory_configuration_data_build',
    'preferred_touhou_character_id_listing_data_iter', 'preferred_touhou_character_id_listing_data_build'
)

from struct import Struct


INVENTORY_CONFIGURATION_STRUCT = Struct('<BB')


def preferred_touhou_character_id_listing_data_build(preferred_touhou_character_id_listing):
    """
    Builds touhou character id listing data.
    
    Parameters
    ----------
    preferred_touhou_character_id_listing : `list<int>`
    
    Returns
    -------
    preferred_touhou_character_id_listing_data : `None | bytes`
    """
    if preferred_touhou_character_id_listing:
        return b''.join([
            touhou_character_id.to_bytes(8, 'little') for touhou_character_id in preferred_touhou_character_id_listing
        ])


def preferred_touhou_character_id_listing_data_iter(preferred_touhou_character_id_listing_data):
    """
    Iterates over touhou character id listing data.
    
    Parameters
    ----------
    preferred_touhou_character_id_listing_data : `None | bytes`
    
    Yields
    ------
    touhou_character_di : `int`
    """
    if (preferred_touhou_character_id_listing_data is not None):
        data_view = memoryview(preferred_touhou_character_id_listing_data)
        for position in range(0, len(preferred_touhou_character_id_listing_data), 8):
            yield int.from_bytes(data_view[position : position + 8], 'little')


def inventory_configuration_data_build(inventory_configuration):
    """
    Builds inventory configuration data.
    
    Parameters
    ----------
    inventory_configuration : `list<(int, int)>`
    
    Returns
    -------
    inventory_configuration_data : `None | bytes`
    """
    if inventory_configuration:
        return b''.join([
            INVENTORY_CONFIGURATION_STRUCT.pack(*configuration_element)
            for configuration_element in inventory_configuration
        ])


def inventory_configuration_data_iter(inventory_configuration_data):
    """
    Iterates over inventory configuration.
    
    Parameters
    ----------
    inventory_configuration_data : `None | bytes`
    
    Yields
    ------
    configuration_element : `(int, int)`
    """
    if inventory_configuration_data is None:
        return
    
    yield from INVENTORY_CONFIGURATION_STRUCT.iter_unpack(inventory_configuration_data)
