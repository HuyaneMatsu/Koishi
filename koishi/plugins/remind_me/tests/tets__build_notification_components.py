import vampytest
from hata import Component, create_container, create_text_display

from ..component_building import build_notification_components
from ..constants import EMOJI_ALERT


def _iter_options():
    yield (
        None,
        [
            create_text_display(f'# {EMOJI_ALERT} REMINDER {EMOJI_ALERT}'),
        ],
    )
    
    yield (
        'Remilia is Truly Wonderful',
        [
            create_text_display(f'# {EMOJI_ALERT} REMINDER {EMOJI_ALERT}'),
            create_container(create_text_display('Remilia is Truly Wonderful')),
        ],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__build_notification_components(note):
    output = build_notification_components(note)
    for element in output:
        vampytest.assert_instance(element, Component)
    return output
