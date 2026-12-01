__all__ = ()

from hata import sanitize_content


def parse_flags_raw(flags_raw):
    """
    Parses raw flags.
    
    Parameters
    ----------
    flags_raw : `str`
    
    Returns
    -------
    flags : `int`
    """
    flags = 0
    reading_allowed = True
    flag_parts = None
    
    for character in flags_raw:
        if reading_allowed:
            if character >= '0' and character <= '9':
                if flag_parts is None:
                    flag_parts = []
                flag_parts.append(character)
                continue
            
            if (flag_parts is not None):
                flags |= 1 << int(''.join(flag_parts))
                flag_parts = None
        
        if character == '\n':
            reading_allowed = True
    
    if (flag_parts is not None):
        flags |= 1 << int(''.join(flag_parts))
        flag_parts = None
    
    return flags


def validate_name(name_name, name):
    """
    Validates the given `name`.
    
    Parameters
    ----------
    name_name : `str`
    name : `str`
    
    Returns
    -------
    error_message : `None | str`
    """
    if '`' in name:
        reason = 'not contain backticks'
    
    else:
        return
    
    return f'A {name_name} may {reason}; got {sanitize_content(name)}.'


def validate_system_name(name):
    """
    Validates the given system name.
    
    Parameters
    ----------
    name : `str`
    
    Returns
    -------
    error_message : `None | str`
    """
    if not name.isascii():
        reason = 'contain only ascii character'
    
    elif any(not (character.isalnum() or character == '_') for character in name):
        reason = 'contain only alpha numerical characters (ascii only) or underscore'
    
    else:
        return
    
    return f'A system name may {reason}; got {sanitize_content(name)}.'


def parse_string_string_listing_raw(string_listing_raw):
    """
    Parses a raw listing.
    
    Parameters
    ----------
    string_listing_raw : `str`
    
    Returns
    -------
    parts : `None | tuple<str>`
    """
    parts = None
    
    for part in string_listing_raw.split('\n'):
        if not part:
            continue
        
        if parts is None:
            parts = []
        
        else:
            if part in parts:
                continue
        
        parts.append(part)
        continue
    
    if (parts is not None):
        parts.sort()
        return tuple(parts)


def validate_safe_booru_tag(safe_booru_tag):
    """
    Validates the given safe-booru tag.
    
    Parameters
    ----------
    safe_booru_tag : `str`
    
    Returns
    -------
    error_message : `None | str`
    """
    if not safe_booru_tag.isascii():
        reason = 'contain only ascii character'
    
    elif any(not (character.isalnum() or character in '_!$\'()*,;') for character in safe_booru_tag):
        reason = 'contain only alpha numerical characters (ascii only) or any of: `_!$\'()*,;`'
    
    else:
        return
    
    return f'A safe-booru-tag may {reason}; got {sanitize_content(safe_booru_tag)}.'
