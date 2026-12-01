import vampytest

from ..data_base_field import data_base_field_create
from ..data_types import UINT64
from ..structure import insert_descriptors


def test__insert_descriptors():
    """
    Tests whether ``insert_descriptors`` works as intended.
    """
    type_attributes = {}
    
    insert_descriptors(
        (
            data_base_field_create('nyan', UINT64),
            data_base_field_create('rawr', UINT64),
            data_base_field_create('pyon', UINT64),
        ),
        type_attributes,
        1,
    )
    
    vampytest.assert_eq(
        {
            ('nyan', 1),
            ('rawr', 2),
            ('pyon', 3),
        },
        {
            (name, value.__reduce__()[1][0])
            for name, value in type_attributes.items()
        },
    )
