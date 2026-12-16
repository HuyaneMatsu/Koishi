import vampytest

from ..helpers import inventory_configuration_data_build


def _iter_options():
    yield (
        [],
        None,
    )
    
    yield (
        [
            (1, 2),
        ],
        b'\x01\x02',
    )
    
    yield (
        [
            (1, 2),
            (2, 4),
        ],
        b'\x01\x02\x02\x04',
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__inventory_configuration_data_build(inventory_configuration):
    output = inventory_configuration_data_build(inventory_configuration)
    vampytest.assert_instance(output, bytes, nullable = True)
    return output
