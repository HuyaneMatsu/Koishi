__all__ = ()

from hata import (
    ButtonStyle, InteractionForm, TIMESTAMP_STYLES, create_button, create_container, create_row, create_section,
    create_separator, create_text_display, create_thumbnail_media, format_unix_time
)

from ..unit_core import (
    produce_relative_date_delta, produce_unix_time_seconds_as_date_time, unix_times_in_second_to_relative_date_delta
)

from .constants import (
    EMOJI_ALERT, EMOJI_CLOSE, EMOJI_PAGE_DECREMENT, EMOJI_PAGE_INCREMENT, REMIND_ME_LISTING_ACTION_ENTRY_DELETED,
    REMIND_ME_LISTING_ACTION_NONE, REMIND_ME_LISTING_ACTION_ENTRY_UNKNOWN, REMIND_ME_LISTING_VIEW_PAGE_SIZE,
    REMIND_ME_THRESHOLD_UPPER
)
from .custom_ids import (
    CUSTOM_ID_REMIND_ME_CLOSE_BUILDER, CUSTOM_ID_REMIND_ME_LISTING_ENTRY_DELETE_BUILDER,
    CUSTOM_ID_REMIND_ME_LISTING_PAGE_VIEW_BUILDER, CUSTOM_ID_REMIND_ME_LISTING_PAGE_VIEW_DECREMENT_DISABLED,
    CUSTOM_ID_REMIND_ME_LISTING_PAGE_VIEW_INCREMENT_DISABLED
)


def produce_remind_me_description(remind_me, now):
    """
    produces remind-me description.
    
    Parameters
    ----------
    remind_me : ``RemindMe``
    now : `int`
    
    Yields
    ------  
    part : `str`
    """
    notify_at = remind_me.notify_at
    yield '### '
    yield from produce_unix_time_seconds_as_date_time(notify_at)
    yield ' UTC; '
    date_time_delta = unix_times_in_second_to_relative_date_delta(now, notify_at)
    yield from produce_relative_date_delta(date_time_delta)
    yield ' '
    yield ('from now' if date_time_delta[0] else 'ago')
    
    notification_scheduled_for = remind_me.notification_scheduled_for
    if notify_at != notification_scheduled_for:
        yield '\n-# Delayed until '
        yield format_unix_time(notification_scheduled_for, TIMESTAMP_STYLES.long_time)
        yield ' due to delivery failure.'


def produce_remind_me_listing_header(user, guild_id, remind_me_listing_length, page_index):
    """
    Produces remind me listing header.
    
    Parameters
    ----------
    user : ``ClientUserBase``
    guild_id : `int`
    remind_me_listing_length : `int`
    page_index : `int`
    
    Yields
    ------
    part : `str`
    """
    yield '# '
    yield user.name_at(guild_id)
    yield '\'s remind-mes\nPage: '
    yield str(page_index + 1)
    yield ' / '
    yield str((remind_me_listing_length + REMIND_ME_LISTING_VIEW_PAGE_SIZE - 1) // REMIND_ME_LISTING_VIEW_PAGE_SIZE)
    yield '\nCount: '
    yield str(remind_me_listing_length)
    yield ' / '
    yield str(REMIND_ME_THRESHOLD_UPPER)


def build_remind_me_create_components(remind_me, now):
    """
    Builds remind me create components.
    
    Parameters
    ----------
    remind_me : ``RemindMe``
    now : `int`
    
    Returns
    -------
    components : ``list<Component>``
    """
    components = []
    
    # Add header
    components.append(create_text_display('# Remind me created'))
    components.append(create_separator())
    
    # Add description
    components.append(create_text_display(
        ''.join([*produce_remind_me_description(remind_me, now)])
    ))
    note = remind_me.note
    if (note is not None):
        components.append(create_container(create_text_display(note)))
    
    components.append(create_separator())
    
    # Add control
    components.append(create_row(
        create_button(
            'View my remind-mes',
            custom_id = CUSTOM_ID_REMIND_ME_LISTING_PAGE_VIEW_BUILDER(remind_me.user_id, 0)
        ),
        create_button(
            'Close',
            EMOJI_CLOSE,
            custom_id = CUSTOM_ID_REMIND_ME_CLOSE_BUILDER(remind_me.user_id),
        ),
    ))
    
    return components


def build_remind_me_listing_components(user, guild_id, remind_me_listing, now, page_index, action):
    """
    Produces remind me listing header.
    
    Parameters
    ----------
    user : ``ClientUserBase``
    guild_id : `int`
    remind_me_listing : ``None | list<RemindMe>``
    now : `int`
    page_index : `int`
    action : `int`
    
    Yields
    ------
    part : `str`
    """
    components = []
    remind_me_listing_length = 0 if remind_me_listing is None else len(remind_me_listing)
    
    # Add header
    
    components.append(create_section(
        create_text_display(
            ''.join([*produce_remind_me_listing_header(user, guild_id, remind_me_listing_length, page_index)])
        ),
        thumbnail = create_thumbnail_media(user.avatar_url_at(guild_id)),
    ))
    components.append(create_separator())
    
    # Add action note
    
    while True:
        if action == REMIND_ME_LISTING_ACTION_NONE:
            break
        elif action == REMIND_ME_LISTING_ACTION_ENTRY_DELETED:
            note = 'Remind-me successfully deleted.'
        elif action == REMIND_ME_LISTING_ACTION_ENTRY_UNKNOWN:
            note = 'Cannot delete unknown remind-me.'
        else:
            break
        
        components.append(create_text_display(note))
        components.append(create_separator())
        break
    
    # Add description
    
    index = page_index * REMIND_ME_LISTING_VIEW_PAGE_SIZE
    end_index = min(index + REMIND_ME_LISTING_VIEW_PAGE_SIZE, remind_me_listing_length)
    
    while index < end_index:
        remind_me = remind_me_listing[index]
        
        components.append(create_text_display(
            ''.join([*produce_remind_me_description(remind_me, now)])
        ))
        note = remind_me.note
        if (note is not None):
            components.append(create_container(create_text_display(note)))
        
        components.append(create_row(
            create_button(
                'Delete',
                custom_id = CUSTOM_ID_REMIND_ME_LISTING_ENTRY_DELETE_BUILDER(
                    remind_me.user_id, page_index, remind_me.entry_id
                ),
                style = ButtonStyle.red,
            )
        ))
        components.append(create_separator())
        index += 1
    
    # Add control
    page_decrement_enabled = page_index > 0
    page_increment_enabled = remind_me_listing_length > (page_index + 1) * REMIND_ME_LISTING_VIEW_PAGE_SIZE
    
    components.append(create_row(
        create_button(
            f'Page {page_index}',
            EMOJI_PAGE_DECREMENT,
            custom_id = (
                CUSTOM_ID_REMIND_ME_LISTING_PAGE_VIEW_BUILDER(user.id, page_index - 1)
                if page_decrement_enabled else
                CUSTOM_ID_REMIND_ME_LISTING_PAGE_VIEW_DECREMENT_DISABLED
            ),
            enabled = page_decrement_enabled,
        ),
        create_button(
            f'Page {page_index + 2}',
            EMOJI_PAGE_INCREMENT,
            custom_id = (
                CUSTOM_ID_REMIND_ME_LISTING_PAGE_VIEW_BUILDER(user.id, page_index + 1)
                if page_increment_enabled else
                CUSTOM_ID_REMIND_ME_LISTING_PAGE_VIEW_INCREMENT_DISABLED
            ),
            enabled = page_increment_enabled,
        ),
        create_button(
            'Close',
            EMOJI_CLOSE,
            custom_id = CUSTOM_ID_REMIND_ME_CLOSE_BUILDER(user.id),
        ),
    ))
    
    return components


def build_notification_components(note):
    """
    Builds notification components.
    
    Parameters
    ----------
    note : `None | str`
    
    Returns
    -------
    components : ``list<Component>``
    """
    components = []
    
    components.append(create_text_display(f'# {EMOJI_ALERT} REMINDER {EMOJI_ALERT}'))
    
    if (note is not None):
        components.append(create_container(create_text_display(note)))
    
    return components


def build_remind_me_deletion_confirmation_form(remind_me, now, page_index):
    """
    Builds a remind-me deletion configuration form.
    
    Parameters
    ----------
    remind_me : ``RemindMe``
    now : `int`
    page_index : `int`
    
    Yields
    ------  
    form : ``InteractionForm``
    """
    components = []
    
    components.append(create_text_display(
        ''.join([*produce_remind_me_description(remind_me, now)])
    ))
    note = remind_me.note
    if (note is not None):
        components.append(create_text_display(note))
    
    return InteractionForm(
        'Deleting remind-me',
        components,
        CUSTOM_ID_REMIND_ME_LISTING_ENTRY_DELETE_BUILDER(
            remind_me.user_id, page_index, remind_me.entry_id
        )
    )
