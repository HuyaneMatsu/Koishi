import vampytest

from ..parsing import build_suggested_time_zone


def _iter_options():
    yield 'KW/orin', 0, 'KW/orin (+00:00)'
    yield 'KW/okuu', +(5 * 3600 + 1800), 'KW/okuu (+05:30)'
    yield 'KW/koishi', -1 * 3600, 'KW/koishi (-01:00)'


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__build_suggested_time_zone(time_zone_name, time_zone_offset):
    output = build_suggested_time_zone(time_zone_name, time_zone_offset)
    vampytest.assert_instance(output, str)
    return output
