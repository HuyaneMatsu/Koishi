import vampytest

from ..content_building import produce_error_message_adventure_depart_on_recovery


def _iter_options():
    now = 1000000
    until = now + 600
    
    yield (
        until,
        now,
        (
            f'You are currently recovering for 10 minutes, until <t:{until:.0f}:T>.\n'
            f'You cannot go on an adventure in the meantime.'
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_error_message_adventure_depart_on_recovery(recovering_until, now):
    output = [*produce_error_message_adventure_depart_on_recovery(recovering_until, now)]
    
    for element in output:
        vampytest.assert_instance(element, str)
    
    return ''.join(output)
