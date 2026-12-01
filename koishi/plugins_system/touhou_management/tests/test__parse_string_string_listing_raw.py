import vampytest

from ..helpers import parse_string_string_listing_raw


def _iter_options():
    yield '\n', None
    yield 'koishi', ('koishi',)
    yield 'komeiji\nkoishi', ('koishi', 'komeiji')


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__parse_string_string_listing_raw(string_listing_raw):
    output = parse_string_string_listing_raw(string_listing_raw)
    vampytest.assert_instance(output, tuple, nullable = True)
    if (output is not None):
        for element in output:
            vampytest.assert_instance(element, str)
    return output
