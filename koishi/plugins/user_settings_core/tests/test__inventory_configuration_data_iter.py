import vampytest

from ..helpers import inventory_configuration_data_iter


def _iter_options():
    yield (
        None,
        [],
    )
    
    yield (
        b'\x01\x02',
        [
            (1, 2),
        ],
    )
    
    yield (
        b'\x01\x02\x02\x04',
        [
            (1, 2),
            (2, 4),
        ],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__inventory_configuration_data_iter(inventory_configuration):
    output = [*inventory_configuration_data_iter(inventory_configuration)]
    
    for element in output:
        vampytest.assert_instance(element, tuple)
    
    return output
