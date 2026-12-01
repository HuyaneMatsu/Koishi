import vampytest

from ..content_building import produce_butcher_recovering_until_footer


def _iter_options():
    now = 10000000
    recovering_until = now + 12
    
    yield (
        now,
        recovering_until,
        (
            f'You are recovering for 12 seconds, until <t:{recovering_until:.0f}:T>.'
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_butcher_recovering_until_footer(now, recovering_until):
    output = [*produce_butcher_recovering_until_footer(now, recovering_until)]
    
    for element in output:
        vampytest.assert_instance(element, str)
    
    return ''.join(output)
