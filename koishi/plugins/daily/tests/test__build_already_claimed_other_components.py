from datetime import datetime as DateTime, timezone as TimeZone

import vampytest
from dateutil.relativedelta import relativedelta as RelativeDelta
from hata import Component, User, create_text_display

from ..component_building import build_already_claimed_other_components


def _iter_options():
    yield (
        DateTime.now(TimeZone.utc) + RelativeDelta(years = 1, months = 1, days = 1, seconds = 10),
        User.precreate(202412110000, name = 'Remilia'),
        0,
        [
            create_text_display(
                '**Remilia already claimed their daily hearts for today\\~**\n'
                'Come back in 1 year, 1 month, 1 day.'
            ),
        ],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__build_already_claimed_other_components(daily_can_claim_at, target_user, guild_id):
    output = build_already_claimed_other_components(daily_can_claim_at, target_user, guild_id)
    vampytest.assert_instance(output, list)
    for element in output:
        vampytest.assert_instance(element, Component)
    return output
