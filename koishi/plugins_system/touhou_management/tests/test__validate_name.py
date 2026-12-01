import vampytest

from ..helpers import validate_name


def _iter_options():
    yield (
        'given name',
        'Koishi',
        None,
    )
    
    yield (
        'given name',
        'Koishi`',
        'A given name may not contain backticks; got Koishi\`.',
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__validate_name(name_name, name):
    output = validate_name(name_name, name)
    vampytest.assert_instance(output, str, nullable = True)
    return output
