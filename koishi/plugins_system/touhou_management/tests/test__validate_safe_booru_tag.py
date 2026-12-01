import vampytest

from ..helpers import validate_safe_booru_tag


def _iter_options():
    yield (
        'Koishi',
        None,
    )
    
    yield (
        'Koishí',
        'A safe-booru-tag may contain only ascii character; got Koishí.',
    )
    
    yield (
        'Koishi+',
        'A safe-booru-tag may contain only alpha numerical characters (ascii only) or any of: `_!$\'()*,;`; got Koishi+.',
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__validate_safe_booru_tag(safe_booru_tag):
    output = validate_safe_booru_tag(safe_booru_tag)
    vampytest.assert_instance(output, str, nullable = True)
    return output
