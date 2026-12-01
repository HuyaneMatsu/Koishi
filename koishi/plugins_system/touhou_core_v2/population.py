__all__ = ('hook_depopulate_by', 'hook_populate_by')


SAFEBOORU_TAG_TO_TOUHOU_CHARACTER = {}
TOUHOU_CHARACTER_LOOKUP = {}
TOUHOU_CHARACTER_NAMES = []
TOUHOU_CHARACTER_BY_SYSTEM_NAME_CACHE = {}


def hook_populate_by(touhou_character):
    """
    Populates the touhou character lookup tables.
    
    Parameters
    ----------
    touhou_character : ``TouhouCharacter``
    """
    # Safe booru tags
    safe_booru_tags = touhou_character.safe_booru_tags
    if (safe_booru_tags is not None):
        for safe_booru_tag in safe_booru_tags:
            SAFEBOORU_TAG_TO_TOUHOU_CHARACTER[safe_booru_tag] = touhou_character
    
    # Matching
    auto_complete_names = touhou_character.auto_complete_names
    if (auto_complete_names is not None):
        for name in auto_complete_names:
            TOUHOU_CHARACTER_LOOKUP[name] = touhou_character
            TOUHOU_CHARACTER_NAMES.append(name)
    
    # By system name
    # Not auto populated.


def hook_depopulate_by(touhou_character):
    """
    Depopulates the touhou character lookup tables.
    
    Parameters
    ----------
    touhou_character : ``TouhouCharacter``
    """
    # Safe booru tags
    safe_booru_tags = touhou_character.safe_booru_tags
    if (safe_booru_tags is not None):
        for safe_booru_tag in safe_booru_tags:
            try:
                entry = SAFEBOORU_TAG_TO_TOUHOU_CHARACTER[safe_booru_tag]
            except KeyError:
                continue
            
            if entry is not touhou_character:
                continue
            
            del SAFEBOORU_TAG_TO_TOUHOU_CHARACTER[safe_booru_tag]
    
    # Matching
    auto_complete_names = touhou_character.auto_complete_names
    if (auto_complete_names is not None):
        for name in auto_complete_names:
            try:
                entry = TOUHOU_CHARACTER_LOOKUP[name]
            except KeyError:
                continue
            
            if entry is not touhou_character:
                continue
            
            del TOUHOU_CHARACTER_LOOKUP[name]
            
            try:
                TOUHOU_CHARACTER_NAMES.remove(name)
            except ValueError:
                pass
    
    # By system name
    system_name = touhou_character.system_name
    try:
        entry = TOUHOU_CHARACTER_BY_SYSTEM_NAME_CACHE[system_name]
    except KeyError:
        pass
    else:
        if entry is touhou_character:
            del TOUHOU_CHARACTER_BY_SYSTEM_NAME_CACHE[system_name]
