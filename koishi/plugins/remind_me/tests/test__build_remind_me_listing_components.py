import vampytest
from hata import (
    ButtonStyle, Component, Icon, IconType, User, create_button, create_container, create_row, create_section,
    create_separator, create_text_display, create_thumbnail_media
)

from ...unit_core import date_time_to_unix_time_seconds

from ..component_building import build_remind_me_listing_components
from ..constants import (
    EMOJI_CLOSE, EMOJI_PAGE_DECREMENT, EMOJI_PAGE_INCREMENT, REMIND_ME_LISTING_ACTION_ENTRY_DELETED,
    REMIND_ME_LISTING_ACTION_NONE
)
from ..remind_me import remind_me_create


def _iter_options():
    user_id = 202611010000
    user = User.precreate(user_id, avatar = Icon(IconType.static, 2), name = 'Koishi')
    guild_id = 0
    now = date_time_to_unix_time_seconds(2016, 5, 14, 0, 0, 0)
    
    yield (
        user,
        guild_id,
        None,
        now,
        0,
        REMIND_ME_LISTING_ACTION_NONE,
        [
            create_section(
                create_text_display(
                    '# Koishi\'s remind-mes\n'
                    'Page: 1 / 0\n'
                    'Count: 0 / 100'
                ),
                thumbnail = create_thumbnail_media(
                    f'https://cdn.discordapp.com/avatars/{user_id}/{user.avatar_hash:0>32x}.png'
                ),
            ),
            create_separator(),
            create_row(
                create_button(
                    'Page 0',
                    EMOJI_PAGE_DECREMENT,
                    custom_id = 'remind_me.listing.view.decrement.d',
                    enabled = False,
                ),
                create_button(
                    'Page 2',
                    EMOJI_PAGE_INCREMENT,
                    custom_id = 'remind_me.listing.view.increment.d',
                    enabled = False,
                ),
                create_button(
                    'Close',
                    EMOJI_CLOSE,
                    custom_id = f'remind_me.close.{user_id:x}',
                ),
            ),
        ],
    )
    
    entry_id_00 = 50
    entry_id_01 = 51
    entry_id_02 = 52
    entry_id_03 = 53
    entry_id_04 = 54
    entry_id_05 = 55
    entry_id_06 = 56
    
    remind_me_00 = remind_me_create(user_id, now + 30, None)
    remind_me_00.entry_id = entry_id_00
    
    remind_me_01 = remind_me_create(user_id, now + 60, None)
    remind_me_01.entry_id = entry_id_01
    
    remind_me_02 = remind_me_create(user_id, now + 90, None)
    remind_me_02.entry_id = entry_id_02
    
    remind_me_03 = remind_me_create(user_id, now + 120, 'Remilia is Truly Wonderful')
    remind_me_03.entry_id = entry_id_03
    
    remind_me_04 = remind_me_create(user_id, now + 150, 'Angel Flandre')
    remind_me_04.entry_id = entry_id_04
    
    remind_me_05 = remind_me_create(user_id, now + 180, None)
    remind_me_05.entry_id = entry_id_05
    
    remind_me_06 = remind_me_create(user_id, now + 210, None)
    remind_me_06.entry_id = entry_id_06
    
    yield (
        user,
        guild_id,
        [
            remind_me_00,
            remind_me_00,
            remind_me_00,
            remind_me_00,
            remind_me_00,
            remind_me_01,
            remind_me_02,
            remind_me_03,
            remind_me_04,
            remind_me_05,
            remind_me_06,
        ],
        now,
        1,
            REMIND_ME_LISTING_ACTION_ENTRY_DELETED,
        [
            create_section(
                create_text_display(
                    '# Koishi\'s remind-mes\n'
                    'Page: 2 / 3\n'
                    'Count: 11 / 100'
                ),
                thumbnail = create_thumbnail_media(
                    f'https://cdn.discordapp.com/avatars/{user_id}/{user.avatar_hash:0>32x}.png'
                ),
            ),
            create_separator(),
            create_text_display('Remind-me successfully deleted.'),
            create_separator(),
            create_text_display('### 2016-05-14 00:01:00 UTC; 1 minute from now'),
            create_row(
                create_button(
                    'Delete',
                    custom_id = f'remind_me.listing.entry_delete.{user_id:x}.{1:x}.{entry_id_01:x}',
                    style = ButtonStyle.red,
                ),
            ),
            create_separator(),
            create_text_display('### 2016-05-14 00:01:30 UTC; 1 minute, 30 seconds from now'),
            create_row(
                create_button(
                    'Delete',
                    custom_id = f'remind_me.listing.entry_delete.{user_id:x}.{1:x}.{entry_id_02:x}',
                    style = ButtonStyle.red,
                ),
            ),
            create_separator(),
            create_text_display('### 2016-05-14 00:02:00 UTC; 2 minutes from now'),
            create_container(
                create_text_display('Remilia is Truly Wonderful'),
            ),
            create_row(
                create_button(
                    'Delete',
                    custom_id = f'remind_me.listing.entry_delete.{user_id:x}.{1:x}.{entry_id_03:x}',
                    style = ButtonStyle.red,
                ),
            ),
            create_separator(),
            create_text_display('### 2016-05-14 00:02:30 UTC; 2 minutes, 30 seconds from now'),
            create_container(
                create_text_display('Angel Flandre'),
            ),
            create_row(
                create_button(
                    'Delete',
                    custom_id = f'remind_me.listing.entry_delete.{user_id:x}.{1:x}.{entry_id_04:x}',
                    style = ButtonStyle.red,
                ),
            ),
            create_separator(),
            create_text_display('### 2016-05-14 00:03:00 UTC; 3 minutes from now'),
            create_row(
                create_button(
                    'Delete',
                    custom_id = f'remind_me.listing.entry_delete.{user_id:x}.{1:x}.{entry_id_05:x}',
                    style = ButtonStyle.red,
                ),
            ),
            create_separator(),
            create_row(
                create_button(
                    'Page 1',
                    EMOJI_PAGE_DECREMENT,
                    custom_id = f'remind_me.listing.view.{user_id:x}.{0:x}',
                    enabled = True,
                ),
                create_button(
                    'Page 3',
                    EMOJI_PAGE_INCREMENT,
                    custom_id = f'remind_me.listing.view.{user_id:x}.{2:x}',
                    enabled = True,
                ),
                create_button(
                    'Close',
                    EMOJI_CLOSE,
                    custom_id = f'remind_me.close.{user_id:x}',
                ),
            ),
        ],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__build_remind_me_listing_components(user, guild_id, remind_me_listing, now, page_index, action):
    output = build_remind_me_listing_components(user, guild_id, remind_me_listing, now, page_index, action)
    for element in output:
        vampytest.assert_instance(element, Component)
    return output
