import vampytest
from hata import InteractionForm, create_text_display

from ...unit_core import date_time_to_unix_time_seconds

from ..component_building import build_remind_me_deletion_confirmation_form
from ..remind_me import remind_me_create


def _iter_options():
    now = date_time_to_unix_time_seconds(2016, 5, 14, 0, 0, 0)
    user_id = 202911060000
    entry_id = 56
    
    remind_me = remind_me_create(user_id, date_time_to_unix_time_seconds(2016, 5, 16, 0, 0, 0), None)
    remind_me.entry_id = entry_id
    
    yield (
        remind_me,
        now,
        2,
        InteractionForm(
            'Deleting remind-me',
            [
                create_text_display(
                    '### 2016-05-16 00:00:00 UTC; 2 days from now'
                ),
            ],
            custom_id = f'remind_me.listing.entry_delete.{user_id:x}.{2:x}.{entry_id:x}'
        ),
    )
    
    remind_me = remind_me_create(user_id, date_time_to_unix_time_seconds(2016, 5, 16, 0, 0, 0), 'hey mister')
    remind_me.entry_id = entry_id
    
    yield (
        remind_me,
        now,
        2,
        InteractionForm(
            'Deleting remind-me',
            [
                create_text_display(
                    '### 2016-05-16 00:00:00 UTC; 2 days from now'
                ),
                create_text_display(
                    'hey mister'
                ),
            ],
            custom_id = f'remind_me.listing.entry_delete.{user_id:x}.{2:x}.{entry_id:x}'
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__build_remind_me_deletion_confirmation_form(remind_me, now, page_index):
    output = build_remind_me_deletion_confirmation_form(remind_me, now, page_index)
    vampytest.assert_instance(output, InteractionForm)
    return output
