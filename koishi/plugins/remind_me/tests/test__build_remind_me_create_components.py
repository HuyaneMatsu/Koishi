import vampytest
from hata import Component, create_button, create_container, create_row, create_separator, create_text_display

from ...unit_core import date_time_to_unix_time_seconds

from ..component_building import build_remind_me_create_components
from ..constants import EMOJI_CLOSE
from ..remind_me import remind_me_create


def _iter_options():
    now = date_time_to_unix_time_seconds(2016, 5, 14, 0, 0, 0)
    user_id = 202610310041
    
    remind_me = remind_me_create(user_id, date_time_to_unix_time_seconds(2016, 5, 16, 0, 0, 0), None)
    
    yield (
        remind_me,
        now,
        [
            create_text_display('# Remind me created'),
            create_separator(),
            create_text_display(
                '### 2016-05-16 00:00:00 UTC; 2 days from now'
            ),
            create_separator(),
            create_row(
                create_button(
                    'View my remind-mes',
                    custom_id = f'remind_me.listing.view.{user_id:x}.{0:x}',
                ),
                create_button(
                    'Close',
                    EMOJI_CLOSE,
                    custom_id = f'remind_me.close.{user_id:x}',
                ),
            ),
        ],
    )
    
    remind_me = remind_me_create(user_id, date_time_to_unix_time_seconds(2016, 5, 16, 0, 0, 0), 'hey mister')
    
    yield (
        remind_me,
        now,
        [
            create_text_display('# Remind me created'),
            create_separator(),
            create_text_display(
                '### 2016-05-16 00:00:00 UTC; 2 days from now'
            ),
            create_container(
                create_text_display('hey mister'),
            ),
            create_separator(),
            create_row(
                create_button(
                    'View my remind-mes',
                    custom_id = f'remind_me.listing.view.{user_id:x}.{0:x}',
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
def test__build_remind_me_create_components(remind_me, now):
    output = [*build_remind_me_create_components(remind_me, now)]
    for element in output:
        vampytest.assert_instance(element, Component)
    
    return output
