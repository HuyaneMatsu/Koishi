__all__ = ('get_time_zone_suggestions', 'parse_duration', 'parse_time_zone_offset')

from re import I as re_ignore_case, compile as re_compile, escape as re_escape

from .constants import DURATION_UNIT_PATTERN, TIME_ZONE_OFFSETS, TIME_ZONE_PATTERN


def parse_duration(value):
    """
    Converts a duration value into duration in seconds.
    
    Parameters
    ----------
    value : `None | str`
        Duration value.
    
    Returns
    -------
    duration : `int`
    """
    if value is None:
        return 0
    
    duration = 0
    
    for match in DURATION_UNIT_PATTERN.finditer(value):
        amount, unit = match.groups()
        
        if unit in ('w', 'W'):
            multiplier = 604800
        
        elif unit in ('d', 'D'):
            multiplier = 86400
        
        elif unit in ('h', 'H'):
            multiplier = 3600
        
        elif unit in ('m', 'M'):
            multiplier = 60
        
        else:
            multiplier = 1
        
        duration += int(amount) * multiplier
    
    return duration


def build_suggested_time_zone(time_zone_name, time_zone_offset):
    """
    Builds a suggested time tone.
    
    Parameters
    ----------
    time_zone_name : `str`
        The time zone's name.
    
    time_zone_offset : `float`
        The time zone's offset.
    
    Returns
    -------
    suggestion : `str`
    """
    prefix = '+' if time_zone_offset >= 0 else '-'
    hours, seconds = divmod(abs(time_zone_offset), 3600)
    minutes = seconds // 60
    
    return f'{time_zone_name} ({prefix}{str(hours).rjust(2, "0")}:{str(minutes).rjust(2, "0")})'


def get_time_zone_suggestions(name):
    """
    Auto completes the given time zone name.
    
    This function is a coroutine.
    
    Parameters
    ----------
    name : `None | str`
        Time zone name.
    
    Returns
    -------
    suggestions : `list<str>`
    """
    if name is None:
        return [build_suggested_time_zone(*item) for item in sorted(TIME_ZONE_OFFSETS.items())[:25]]
    
    match = TIME_ZONE_PATTERN.fullmatch(name)
    if (match is not None):
        name = match.group(1)
    
    time_zone_pattern = re_compile('.*?'.join(re_escape(char) for char in name), re_ignore_case)
    matches = []
    
    for (time_zone_name, time_zone_offset) in TIME_ZONE_OFFSETS.items():
        parsed = time_zone_pattern.search(time_zone_name)
        if parsed is None:
            continue
        
        match_start = parsed.start()
        match_length = parsed.end() - match_start
        
        matches.append(((time_zone_name, time_zone_offset), (match_length, match_start)))
    
    if not matches:
        return []
    
    matches.sort()
    return [build_suggested_time_zone(*item[0]) for item in matches]


def parse_time_zone_offset(name):
    """
    Gets the zone offset for the given name.
    
    Parameters
    ----------
    name : `None | str`
        The name to get time zone offset for.
    
    Returns
    -------
    time_zone_offset : `int`
    """
    if (name is None):
        return 0
    
    match = TIME_ZONE_PATTERN.fullmatch(name)
    if (match is not None):
        name = match.group(1)
    
    try:
        return TIME_ZONE_OFFSETS[name]
    except KeyError:
        pass
    
    time_zone_pattern = re_compile('.*?'.join(re_escape(char) for char in name), re_ignore_case)

    accurate_time_zone_offset = 0
    accurate_match_key = None
    
    for time_zone_name, time_zone_offset in TIME_ZONE_OFFSETS.items():
        parsed = time_zone_pattern.search(time_zone_name)
        if parsed is None:
            continue
        
        match_start = parsed.start()
        match_length = parsed.end() - match_start
        
        match_rate = (match_length, match_start)
        if (accurate_match_key is not None) and (accurate_match_key < match_rate):
            continue
        
        accurate_time_zone_offset = time_zone_offset
        accurate_match_key = match_rate
    
    return accurate_time_zone_offset
