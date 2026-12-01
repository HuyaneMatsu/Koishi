import vampytest

from ..content_building import produce_touhou_character_preference_add_limit_description


def _iter_options():
    yield (
        4,
        'Cannot add more touhou character to the preference; 4 / 3.'
    )
    

@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_touhou_character_preference_add_limit_description(length):
    parts = [*produce_touhou_character_preference_add_limit_description(length)]
    for part in parts:
        vampytest.assert_instance(part, str)
    return ''.join(parts)
