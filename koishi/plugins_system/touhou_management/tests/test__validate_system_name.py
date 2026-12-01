import vampytest

from ..helpers import validate_system_name


def _iter_options():
    yield (
        'Koishi',
        None,
    )
    
    yield (
        'Koishí',
        'A system name may contain only ascii character; got Koishí.',
    )
    
    yield (
        'Koishi+',
        'A system name may contain only alpha numerical characters (ascii only) or underscore; got Koishi+.',
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__validate_system_name_tag(system_name_tag):
    output = validate_system_name(system_name_tag)
    vampytest.assert_instance(output, str, nullable = True)
    return output
