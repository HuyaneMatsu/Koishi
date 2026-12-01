__all__ = ()

from time import gmtime as unix_time_to_date_time_struct

from hata.ext.slash import P

from ...bot_utils.time import unix_time_seconds_get
from ...bots import FEATURE_CLIENTS

from ..reminder_notification_delivery_core import reminder_looper_ensure_step_at_unix_time_seconds
from ..unit_core import (
    check_relative_date_ranges, date_time_to_unix_time_seconds, get_time_zone_suggestions, parse_duration,
    parse_time_zone_offset, unix_time_seconds_add_relative_date_delta
)

from .component_building import (
    build_remind_me_create_components, build_remind_me_deletion_confirmation_form, build_remind_me_listing_components
)
from .constants import (
    REMIND_ME_LISTING_ACTION_ENTRY_DELETED, REMIND_ME_LISTING_ACTION_NONE, REMIND_ME_LISTING_ACTION_ENTRY_UNKNOWN,
    REMIND_ME_THRESHOLD_UPPER
)
from .custom_ids import (
    CUSTOM_ID_REMIND_ME_CLOSE_PATTERN, CUSTOM_ID_REMIND_ME_LISTING_ENTRY_DELETE_PATTERN,
    CUSTOM_ID_REMIND_ME_LISTING_PAGE_VIEW_DECREMENT_DISABLED, CUSTOM_ID_REMIND_ME_LISTING_PAGE_VIEW_INCREMENT_DISABLED,
    CUSTOM_ID_REMIND_ME_LISTING_PAGE_VIEW_PATTERN
)
from .looping import REMINDER_LOOPER
from .queries import remind_me_delete, remind_me_insert, remind_me_listing_get
from .remind_me import remind_me_create


CATEGORY_REMIND_ME = FEATURE_CLIENTS.interactions(
    None,
    name = 'remind-me',
    integration_types = ['guild_install', 'user_install'],
    is_global = True,
)


@CATEGORY_REMIND_ME.interactions(
    name = 'at',
)
async def command_remind_me_at(
    client,
    interaction_event,
    note : P(str, min_length = 0, max_length = 500, name = 'note') = None,
    year : P('number', 'year', min_value = 1970, max_value = 3000) = -1,
    month: P('number', 'month', min_value = 1, max_value = 12) = -1,
    day: P('number', 'day', min_value = 1, max_value = 31) = -1,
    hour: P('number', 'hour', min_value = 0, max_value = 23) = -1,
    minute: P('number', 'minute', min_value = 0, max_value = 59) = -1,
    second: P('number', 'second', min_value = 0, max_value = 59) = -1,
    time_zone: P('str', 'Time zone or UTC if omitted.') = None,
    daylight_saving_time : P('bool', 'Whether should apply date time saving shift to time zone offset.') = False,
):
    """
    Reminds you at the given absolute time.
    
    This function is a coroutine.
    
    Parameters
    ----------
    client : ``Client``
        The client receiving this interaction.
    
    interaction_event : ``InteractionEvent``
        The received interaction event.
    
    note : `None | str` = `None, Optional
        Not to notify with.
    
    year : `int` = `1`, Optional
        Absolute years.
    
    month : `int` = `1`, Optional
        Absolute months.
    
    day : `int` = `1`, Optional
        Absolute days.
    
    hour : `int` = `0`, Optional
        Absolute hours.
    
    minute : `int` = `0`, Optional
        Absolute minutes.
    
    second : `int` = `0`, Optional
        Absolute hours.
    
    time_zone : `None | str` = None, Optional
        Timezone offset in hours.
    
    daylight_saving_time : `bool`
        Whether the time zone currently in a daylight saving mode.
    """
    await client.interaction_application_command_acknowledge(
        interaction_event,
        show_for_invoking_user_only = True,
        wait = False,
    )
    
    while True:
        if (note is not None) and (len(note) > 500):
            error_message = 'Note cannot be longer than 500 code points'
            break
        
        time_offset = parse_time_zone_offset(time_zone)
        if daylight_saving_time:
            time_offset += 3600
        
        now = unix_time_seconds_get()
        
        if ((year == -1) or (month == -1) or (day == -1) or (hour == -1) or (minute == -1) or (second == -1)):
            date_time_struct = unix_time_to_date_time_struct(now + time_offset)
            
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
        
        if unix_time_seconds <= now:
            error_message = 'Cannot remind you in the past.'
            break
        
        remind_me_listing = await remind_me_listing_get(interaction_event.user_id)
        if (remind_me_listing is not None) and (len(remind_me_listing) > REMIND_ME_THRESHOLD_UPPER):
            error_message = f'You cannot add more than {REMIND_ME_THRESHOLD_UPPER} remind-me-s.'
            break
        
        remind_me = remind_me_create(
            interaction_event.user_id,
            unix_time_seconds,
            note,
        )
        await remind_me_insert(remind_me)
        reminder_looper_ensure_step_at_unix_time_seconds(REMINDER_LOOPER, unix_time_seconds)
        
        await client.interaction_response_message_edit(interaction_event, '-# _ _ ')
        await client.interaction_response_message_delete(interaction_event)
        
        await client.interaction_followup_message_create(
            interaction_event,
            allowed_mentions = None,
            components = build_remind_me_create_components(remind_me, now),
        )
        return
    
    
    await client.interaction_response_message_edit(
        interaction_event,
        content = error_message,
    )


@command_remind_me_at.autocomplete('time_zone')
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


@CATEGORY_REMIND_ME.interactions(
    name = 'after',
)
async def command_remind_me_after(
    client,
    interaction_event,
    note : P(str, min_length = 0, max_length = 500, name = 'note') = None,
    duration_string : P(str, 'The duration to remind you after', 'duration') = None,
):
    """
    Reminds you at the given duration.
    
    This function is a coroutine.
    
    Parameters
    ----------
    client : ``Client``
        The client receiving this interaction.
    
    interaction_event : ``InteractionEvent``
        The received interaction event.
    
    duration_string : `None | str` = `None`, Optional
        Duration to remind after.
    """
    await client.interaction_application_command_acknowledge(
        interaction_event,
        show_for_invoking_user_only = True,
        wait = False,
    )
    
    while True:
        if (note is not None) and (len(note) > 500):
            error_message = 'Note cannot be longer than 500 code points'
            break
        
        duration = parse_duration(duration_string)
        if duration <= 0:
            error_message = 'Cannot remind you in the past.'
            break
        
        now = unix_time_seconds_get()
        unix_time_seconds = now + duration
        
        remind_me_listing = await remind_me_listing_get(interaction_event.user_id)
        if (remind_me_listing is not None) and (len(remind_me_listing) > REMIND_ME_THRESHOLD_UPPER):
            error_message = f'You cannot add more than {REMIND_ME_THRESHOLD_UPPER} remind-me-s.'
            break
        
        remind_me = remind_me_create(
            interaction_event.user_id,
            unix_time_seconds,
            note,
        )
        await remind_me_insert(remind_me)
        reminder_looper_ensure_step_at_unix_time_seconds(REMINDER_LOOPER, unix_time_seconds)
        
        await client.interaction_response_message_edit(interaction_event, '-# _ _ ')
        await client.interaction_response_message_delete(interaction_event)
        
        await client.interaction_followup_message_create(
            interaction_event,
            allowed_mentions = None,
            components = build_remind_me_create_components(remind_me, now),
        )
        return
    
    
    await client.interaction_response_message_edit(
        interaction_event,
        content = error_message,
    )


@CATEGORY_REMIND_ME.interactions(
    name = 'after-relative',
)
async def command_remind_me_after_relative(
    client,
    interaction_event,
    note : P(str, min_length = 0, max_length = 500, name = 'note') = None,
    years : P('number', 'years', min_value = 0, max_value = 100) = 0,
    months: P('number', 'months', min_value = 0, max_value = 11) = 0,
    days: P('number', 'days', min_value = 0, max_value = 30) = 0,
    hours: P('number', 'hours', min_value = 0, max_value = 23) = 0,
    minutes: P('number', 'minutes', min_value = 0, max_value = 59) = 0,
    seconds: P('number', 'seconds', min_value = 0, max_value = 59) = 0,
):
    """
    Reminds you at the given relative time.
    
    This function is a coroutine.
    
    Parameters
    ----------
    client : ``Client``
        The client receiving this interaction.
    
    interaction_event : ``InteractionEvent``
        The received interaction event.
    
    note : `None | str` = `None, Optional
        Not to notify with.
    
    years : `int` = `1`, Optional
        Absolute years.
    
    months : `int` = `1`, Optional
        Absolute months.
    
    days : `int` = `1`, Optional
        Absolute days.
    
    hours : `int` = `0`, Optional
        Absolute hours.
    
    minutes : `int` = `0`, Optional
        Absolute minutes.
    
    seconds : `int` = `0`, Optional
        Absolute hours.
    """
    await client.interaction_application_command_acknowledge(
        interaction_event,
        show_for_invoking_user_only = True,
        wait = False,
    )
    
    while True:
        if (note is not None) and (len(note) > 500):
            error_message = 'Note cannot be longer than 500 code points'
            break
        
        error_message = check_relative_date_ranges(years, months, days, hours, minutes, seconds)
        if (error_message is not None):
            break
        
        now = unix_time_seconds_get()
        
        unix_time_seconds = unix_time_seconds_add_relative_date_delta(
            now, (True, years, months, days, hours, minutes, seconds)
        )
        if unix_time_seconds <= now:
            error_message = 'Cannot remind you in the past.'
            break
        
        remind_me_listing = await remind_me_listing_get(interaction_event.user_id)
        if (remind_me_listing is not None) and (len(remind_me_listing) > REMIND_ME_THRESHOLD_UPPER):
            error_message = f'You cannot add more than {REMIND_ME_THRESHOLD_UPPER} remind-me-s.'
            break
        
        remind_me = remind_me_create(
            interaction_event.user_id,
            unix_time_seconds,
            note,
        )
        await remind_me_insert(remind_me)
        reminder_looper_ensure_step_at_unix_time_seconds(REMINDER_LOOPER, unix_time_seconds)
        
        await client.interaction_response_message_edit(interaction_event, '-# _ _ ')
        await client.interaction_response_message_delete(interaction_event)
        
        await client.interaction_followup_message_create(
            interaction_event,
            allowed_mentions = None,
            components = build_remind_me_create_components(remind_me, now),
        )
        return
    
    
    await client.interaction_response_message_edit(
        interaction_event,
        content = error_message,
    )


@CATEGORY_REMIND_ME.interactions(
    name = 'list',
)
async def command_remind_me_list(
    client,
    interaction_event,
):
    """
    Shows your reminders.
    
    This function is a coroutine.
    
    Parameters
    ----------
    client : ``Client``
        The client receiving this interaction.
    
    interaction_event : ``InteractionEvent``
        The received interaction event.
    """
    await client.interaction_application_command_acknowledge(
        interaction_event,
        wait = False,
    )
    
    remind_me_listing = await remind_me_listing_get(interaction_event.user_id)
    
    await client.interaction_response_message_edit(
        interaction_event,
        components = build_remind_me_listing_components(
            interaction_event.user,
            interaction_event.guild_id,
            remind_me_listing,
            unix_time_seconds_get(),
            0,
            REMIND_ME_LISTING_ACTION_NONE,
        ),
        allowed_mentions = None,
    )


@FEATURE_CLIENTS.interactions(custom_id = [
    CUSTOM_ID_REMIND_ME_LISTING_PAGE_VIEW_DECREMENT_DISABLED,
    CUSTOM_ID_REMIND_ME_LISTING_PAGE_VIEW_INCREMENT_DISABLED,
])
async def handle_dummy_interaction():
    """
    Handles a dummy interaction.
    
    This function is a coroutine.
    """


@FEATURE_CLIENTS.interactions(
    custom_id = CUSTOM_ID_REMIND_ME_CLOSE_PATTERN,
)
async def handle_close_interaction(client, interaction_event, user_id):
    """
    Handles a close interaction.
    
    Parameters
    ----------
    client : ``Client``
        The client receiving this interaction.
    
    interaction_event : ``InteractionEvent``
        The received interaction event.
    
    user_id : `str`
        The source user's identifier encoded as hexadecimal.
    """
    try:
        user_id = int(user_id, 16)
    except ValueError:
        return
    
    if user_id != interaction_event.user_id:
        return
    
    await client.interaction_component_acknowledge(interaction_event)
    await client.interaction_response_message_delete(interaction_event)


@FEATURE_CLIENTS.interactions(
    custom_id = CUSTOM_ID_REMIND_ME_LISTING_PAGE_VIEW_PATTERN,
)
async def handle_listing_view_interaction(client, interaction_event, user_id, page_index):
    """
    handles a listing view interaction
    
    Parameters
    ----------
    client : ``Client``
        The client receiving this interaction.
    
    interaction_event : ``InteractionEvent``
        The received interaction event.
    
    user_id : `str`
        The source user's identifier encoded as hexadecimal.
    
    page_index : `str`
        Page index to show encoded as hexadecimal.
    """
    try:
        user_id = int(user_id, 16)
        page_index = int(page_index, 16)
    except ValueError:
        return
    
    if user_id != interaction_event.user_id:
        return
    
    await client.interaction_component_acknowledge(
        interaction_event,
        wait = False,
    )
    
    remind_me_listing = await remind_me_listing_get(interaction_event.user_id)
    
    await client.interaction_response_message_edit(
        interaction_event,
        components = build_remind_me_listing_components(
            interaction_event.user,
            interaction_event.guild_id,
            remind_me_listing,
            unix_time_seconds_get(),
            page_index,
            REMIND_ME_LISTING_ACTION_NONE,
        ),
        allowed_mentions = None,
    )


@FEATURE_CLIENTS.interactions(
    custom_id = CUSTOM_ID_REMIND_ME_LISTING_ENTRY_DELETE_PATTERN,
)
async def handle_listing_entry_delete(client, interaction_event, user_id, page_index, entry_id):
    """
    handles a listing delete entry interaction.
    
    Parameters
    ----------
    client : ``Client``
        The client receiving this interaction.
    
    interaction_event : ``InteractionEvent``
        The received interaction event.
    
    user_id : `str`
        The source user's identifier encoded as hexadecimal.
    
    page_index : `str`
        Page index to show encoded as hexadecimal.
    
    entry_id : `str`
        The entry's identifier as hexadecimal.
    """
    try:
        user_id = int(user_id, 16)
        page_index = int(page_index, 16)
        entry_id = int(entry_id, 16)
    except ValueError:
        return
    
    if user_id != interaction_event.user_id:
        return
    
    remind_me_listing = await remind_me_listing_get(interaction_event.user_id)
    if (remind_me_listing is None):
        remind_me = None
    else:
        for remind_me in remind_me_listing:
            if remind_me.entry_id == entry_id:
                break
        else:
            remind_me = None
    
    while True:
        if (remind_me is None):
            action = REMIND_ME_LISTING_ACTION_ENTRY_UNKNOWN
            break
        
        if remind_me.notify_at == remind_me.notification_scheduled_for:
            await client.interaction_form_send(
                interaction_event,
                build_remind_me_deletion_confirmation_form(remind_me, unix_time_seconds_get(), page_index),
            )
            return
    
        await client.interaction_component_acknowledge(
            interaction_event,
            wait = False,
        )
        
        await remind_me_delete(user_id, entry_id)
        action = REMIND_ME_LISTING_ACTION_ENTRY_DELETED
        break
    
    await client.interaction_response_message_edit(
        interaction_event,
        components = build_remind_me_listing_components(
            interaction_event.user,
            interaction_event.guild_id,
            remind_me_listing,
            unix_time_seconds_get(),
            page_index,
            action,
        ),
        allowed_mentions = None,
    )


@FEATURE_CLIENTS.interactions(
    custom_id = CUSTOM_ID_REMIND_ME_LISTING_ENTRY_DELETE_PATTERN,
    target = 'form',
)
async def handle_listing_entry_delete_form_submit(client, interaction_event, user_id, page_index, entry_id):
    """
    handles a listing delete entry form submit interaction.
    
    Parameters
    ----------
    client : ``Client``
        The client receiving this interaction.
    
    interaction_event : ``InteractionEvent``
        The received interaction event.
    
    user_id : `str`
        The source user's identifier encoded as hexadecimal.
    
    page_index : `str`
        Page index to show encoded as hexadecimal.
    
    entry_id : `str`
        The entry's identifier as hexadecimal.
    """
    try:
        user_id = int(user_id, 16)
        page_index = int(page_index, 16)
        entry_id = int(entry_id, 16)
    except ValueError:
        return
    
    if user_id != interaction_event.user_id:
        return
    
    await client.interaction_component_acknowledge(
        interaction_event,
        wait = False,
    )
    
    await remind_me_delete(user_id, entry_id)
    remind_me_listing = await remind_me_listing_get(interaction_event.user_id)
    
    await client.interaction_response_message_edit(
        interaction_event,
        components = build_remind_me_listing_components(
            interaction_event.user,
            interaction_event.guild_id,
            remind_me_listing,
            unix_time_seconds_get(),
            page_index,
            REMIND_ME_LISTING_ACTION_ENTRY_DELETED,
        ),
        allowed_mentions = None,
    )
