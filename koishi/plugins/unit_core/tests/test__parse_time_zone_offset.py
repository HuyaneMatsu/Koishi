import vampytest

from ..parsing import parse_time_zone_offset


def _iter_options():
    yield None, 0
    yield '+7', 0
    yield 'car', 2 * 3600
    yield 'darwin', 9 * 3600 + 1800


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__parse_time_zone_offset(name):
    output = parse_time_zone_offset(name)
    vampytest.assert_instance(output, int)
    return output
