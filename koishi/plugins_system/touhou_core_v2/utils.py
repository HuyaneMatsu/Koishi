__all__ = (
    'get_touhou_character_by_system_name', 'touhou_character_id_listing_resolves', 'produce_touhou_character_name'
)

from .character import (
    TOUHOU_CHARACTER_SHIFT_FAMILY_NAME_REFERENCES_LOCATION_OWNERSHIP, TOUHOU_CHARACTER_SHIFT_SECONDARY_NAME_AT_MIDDLE,
    TOUHOU_CHARACTER_DATA_BASE
)
from .population import TOUHOU_CHARACTER_BY_SYSTEM_NAME_CACHE


def get_touhou_character_by_system_name(system_name):
    """
    Tries to get the touhou character based on their system name. Caches the result.
    
    Parameters
    ----------
    system_name : `str`
    
    Returns
    -------
    touhou_character : ``TouhouCharacter``
    """
    try:
        touhou_character = TOUHOU_CHARACTER_BY_SYSTEM_NAME_CACHE[system_name]
    except KeyError:
        for touhou_character in TOUHOU_CHARACTER_DATA_BASE.entries.values():
            if touhou_character.system_name == system_name:
                break
        else:
            touhou_character = None
        
        TOUHOU_CHARACTER_BY_SYSTEM_NAME_CACHE[system_name] = touhou_character
    
    if (touhou_character is not None):
        return touhou_character
    
    raise RuntimeError(f'{system_name} does not reference any touhou character.')


def produce_touhou_character_name(touhou_character):
    """
    Produces the touhou character's name.
    
    Parameters
    ----------
    touhou_character : ``TouhouCharacter``
    
    Yields
    ------
    part : `str`
    """
    produced = False
    flags = touhou_character.flags
    
    family_name = touhou_character.family_name
    if (family_name is not None):
        produced = True
        yield family_name
        
        if (flags >> TOUHOU_CHARACTER_SHIFT_FAMILY_NAME_REFERENCES_LOCATION_OWNERSHIP) & 1:
            yield ' no'
    
    secondary_name = touhou_character.secondary_name
    secondary_name_at_middle = (flags >> TOUHOU_CHARACTER_SHIFT_SECONDARY_NAME_AT_MIDDLE) & 1
    if (secondary_name is not None) and secondary_name_at_middle:
        if produced:
            yield ' '
        else:
            produced = True
        
        yield secondary_name
    
    given_name = touhou_character.given_name
    if (given_name is not None):
        if produced:
            yield ' '
        else:
            produced = True
        
        yield given_name
    
    if (secondary_name is not None) and (not secondary_name_at_middle):
        if produced:
            yield ' '
        else:
            produced = True
        
        yield secondary_name
    
    if not produced:
        yield 'Unknown'


def touhou_character_id_listing_resolves(touhou_character_id_listing):
    """
    Resolves teh touhou character identifiers.
    
    Parameters
    ----------
    touhou_character_id_listing : `None | tuple<int>`
    
    Returns
    -------
    touhou_character_listing : ``None | list<TouhouCharacter>``
    """
    touhou_character_listing = None
    
    if (touhou_character_id_listing is not None):
        for touhou_character_id in touhou_character_id_listing:
            try:
                touhou_character = TOUHOU_CHARACTER_DATA_BASE.entries[touhou_character_id]
            except KeyError:
                continue
            
            if touhou_character_listing is None:
                touhou_character_listing = []
            
            touhou_character_listing.append(touhou_character)
    
    return touhou_character_listing
