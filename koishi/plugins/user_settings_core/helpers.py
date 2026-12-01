__all__ = ()


def pack_preferred_touhou_character_id_listing(preferred_touhou_character_id_listing):
    """
    Packs `preferred_touhou_character_id_listing`.
    
    Parameters
    ----------
    preferred_touhou_character_id_listing : `None | tuple<int>`
    
    Returns
    -------
    preferred_touhou_character_id_listing_data : `None | bytes`
    """
    if preferred_touhou_character_id_listing is None:
        preferred_touhou_character_id_listing_data = None
    
    else:
        preferred_touhou_character_id_listing_data = b''.join([
            touhou_character_id.to_bytes(8, 'little') for touhou_character_id in preferred_touhou_character_id_listing
        ])
    
    return preferred_touhou_character_id_listing_data


def unpack_preferred_touhou_character_id_listing_data(preferred_touhou_character_id_listing_data):
    """
    Unpacks `preferred_touhou_character_id_listing_data`.
    
    Parameters
    ----------
    preferred_touhou_character_id_listing_data : `None | bytes`
    
    Returns
    -------
    preferred_touhou_character_id_listing : `None | tuple<int>`
    """
    if preferred_touhou_character_id_listing_data is None:
        preferred_touhou_character_id_listing = None
    else:
        data_view = memoryview(preferred_touhou_character_id_listing_data)
        preferred_touhou_character_id_listing = (*(
            int.from_bytes(data_view[position : position + 8], 'little')
            for position in range(0, len(preferred_touhou_character_id_listing_data), 8)
        ),)
    
    return preferred_touhou_character_id_listing
