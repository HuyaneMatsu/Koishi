__all__ = ()

from time import gmtime as unix_time_to_date_time_struct

from hata import id_to_unix_time
from hata.discord.utils import DATETIME_MAX, DATETIME_MIN
from hata.ext.slash import P

from ...bots import FEATURE_CLIENTS
from ...bot_utils.time import unix_time_seconds_get

from ..unit_core import (
    check_relative_date_ranges, parse_time_zone_offset, get_time_zone_suggestions, date_time_to_unix_time_seconds,
    unix_time_seconds_add_relative_date_delta
)

from .content_building import produce_format_time_content


CATEGORY_FORMAT_TIME = FEATURE_CLIENTS.interactions(
    None,
    integration_types = ['guild_install', 'user_install'],
    is_global = True,
    name = 'format-time',
    description = 'Formats the given time.',
)


@CATEGORY_FORMAT_TIME.interactions(name = 'absolute')
async def format_absolute(
    client,
    interaction_event,
    year : P('number', 'year', min_value = DATETIME_MIN.year, max_value = DATETIME_MAX.year) = -1,
    month: P('number', 'days', min_value = 1, max_value = 12) = -1,
    day: P('number', 'days', min_value = 1, max_value = 31) = -1,
    hour: P('number', 'hours', min_value = 0, max_value = 23) = -1,
    minute: P('number', 'minutes', min_value = 0, max_value = 59) = -1,
    second: P('number', 'seconds', min_value = 0, max_value = 59) = -1,
    time_zone: P('str', 'Time zone or UTC if omitted.') = None,
    daylight_saving_time : P('bool', 'Whether should apply date time saving shift to time zone offset.') = False,
):
    """
    Formats the given time.
    
    This function is a coroutine.
    
    Parameters
    ----------
    client : ``Client``
        The client receiving this interaction.
    
    interaction_event : ``InteractionEvent``
        The received interaction event.
    
    year : `int` = `-1`, Optional
        Absolute years.
    
    month : `int` = `-1`, Optional
        Absolute months.
    
    day : `int` = `-1`, Optional
        Absolute days.
    
    hour : `int` = `-1`, Optional
        Absolute hours.
    
    minute : `int` = `-1`, Optional
        Absolute minutes.
    
    second : `int` = `-1`, Optional
        Absolute hours.
    
    time_zone : `None | str` = None, Optional
        Timezone offset in hours.
    
    daylight_saving_time : `bool`
        Whether the time zone currently in a daylight saving mode.
    """
    time_offset = parse_time_zone_offset(time_zone)
    if daylight_saving_time:
        time_offset += 3600
    
    if ((year == -1) or (month == -1) or (day == -1) or (hour == -1) or (minute == -1) or (second == -1)):
        date_time_struct = unix_time_to_date_time_struct(unix_time_seconds_get() + time_offset)
        
        if (year == -1):
            year = date_time_struct.tm_year
        
        if (month == -1):
            month = date_time_struct.tm_mon
        
        if (day == -1):
            day = date_time_struct.tm_mday
        
        if (hour == -1):
            hour = date_time_struct.tm_hour
        
        if (minute == -1):
            minute = date_time_struct.tm_min
        
        if (second == -1):
            second = date_time_struct.tm_sec
    
    unix_time_seconds = date_time_to_unix_time_seconds(year, month, day, hour, minute, second) - time_offset
    
    await client.interaction_response_message_create(
        interaction_event,
        content = ''.join([*produce_format_time_content(unix_time_seconds)]),
    )


@format_absolute.autocomplete('time_zone')
async def autocomplete_time_zone(value):
    """
    Autocompletes the given time zone value.
    
    This function is a coroutine.
    
    Parameters
    ----------
    value : `None | str`
        The typed in value.
    
    Returns
    -------
    suggestions : `list<str>`
    """
    return get_time_zone_suggestions(value)


@CATEGORY_FORMAT_TIME.interactions(name = 'now')
async def format_now(
    client,
    interaction_event,
):
    """
    Formats the current time.
    
    This function is a coroutine.
    
    Parameters
    ----------
    client : ``Client``
        The client receiving this interaction.
    
    interaction_event : ``InteractionEvent``
        The received interaction event.
    """
    await client.interaction_response_message_create(
        interaction_event,
        content = ''.join([*produce_format_time_content(unix_time_seconds_get())]),
    )


@CATEGORY_FORMAT_TIME.interactions(name = 'relative')
async def format_relative(
    client,
    interaction_event,
    positive : ('bool', 'positive') = True,
    years : ('number', 'years') = 0,
    months: ('number', 'days') = 0,
    days: ('number', 'days') = 0,
    hours: ('number', 'hours') = 0,
    minutes: ('number', 'minutes') = 0,
    seconds: ('number', 'seconds') = 0,
):
    """
    Format the given relative time.
    
    This function is a coroutine.
    
    Parameters
    ----------
    client : ``Client``
        The client receiving this interaction.
    
    interaction_event : ``InteractionEvent``
        The received interaction event.
    
    positive : `bool` = `True`, Optional
        Whether 
    
    years : `int` = `0`, Optional
        Relative years.
    
    months : `int` = `0`, Optional
        Relative months.
    
    days : `int` = `0`, Optional
        Relative days.
    
    hours : `int` = `0`, Optional
        Relative hours.
    
    minutes : `int`
        Relative minutes.
    
    seconds : `int` = `0`, Optional
        Relative hours.
    """
    error_message = check_relative_date_ranges(years, months, days, hours, minutes, seconds)
    if (error_message is not None):
        await client.interaction_response_message_create(
            interaction_event, content = error_message, show_for_invoking_user_only = True
        )
        return
    
    await client.interaction_response_message_create(
        interaction_event,
        content = ''.join([*produce_format_time_content(
            unix_time_seconds_add_relative_date_delta(
                unix_time_seconds_get(),
                (positive, years, months, days, hours, minutes, seconds),
            ),
        )]),
    )


@CATEGORY_FORMAT_TIME.interactions(name = 'snowflake')
async def format_snowflake(
    client,
    interaction_event,
    snowflake: P('int', 'snowflake'),
):
    """
    Formats the given Discord id.
    
    This function is a coroutine.
    
    Parameters
    ----------
    client : ``Client``
        The client receiving this interaction.
    
    interaction_event : ``InteractionEvent``
        The received interaction event.
    
    snowflake : `int`
        The snowflake to convert to date.
    """
    if snowflake < 0:
        snowflake = 0
    elif snowflake > 3044420458905600000:
        snowflake = 3044420458905600000
    
    await client.interaction_response_message_create(
        interaction_event,
        content = ''.join([*produce_format_time_content(id_to_unix_time(snowflake))]),
    )


@CATEGORY_FORMAT_TIME.interactions(name = 'unix')
async def format_unix(
    client,
    interaction_event,
    unix_time_seconds: P('int', 'unix-time'),
):
    """
    Formats the given unix time.
    
    This function is a coroutine.
    
    Parameters
    ----------
    client : ``Client``
        The client receiving this interaction.
    
    interaction_event : ``InteractionEvent``
        The received interaction event.
    
    unix_time : `int`
        The unix time to convert to date.
    """
    await client.interaction_response_message_create(
        interaction_event,
        content = ''.join([*produce_format_time_content(unix_time_seconds)]),
    )
