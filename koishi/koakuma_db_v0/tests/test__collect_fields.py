import vampytest

from ..data_base_field import data_base_field_create
from ..data_types import ENTRY_ID, UINT64
from ..structure import collect_fields


def test__collect_fields():
    """
    Tests whether ``collect_fields`` works as intended.
    """
    type_0 = type(
        'type_0',
        (),
        {
            '__fields__': (
                data_base_field_create('nyan', UINT64),
                data_base_field_create('rawr', UINT64),
            ),
        },
    )
    
    output = collect_fields(
        type,
        (type_0, ),
        {
            'pyon': UINT64,
        },
    )
    
    vampytest.assert_eq(
        output,
        (
            data_base_field_create('nyan', UINT64),
            data_base_field_create('pyon', UINT64),
            data_base_field_create('rawr', UINT64),
        ),
    )


def test__collect_fields__multiple_bases():
    """
    Tests whether ``collect_fields`` works as intended.
    """
    type_0 = type(
        'type_0',
        (),
        {
            '__fields__': (
                data_base_field_create('nyan', UINT64),
                data_base_field_create('rawr', UINT64),
            ),
        },
    )
    
    with vampytest.assert_raises(RuntimeError):
        collect_fields(
            type,
            (type_0, type_0),
            {
                'pyon': UINT64,
            },
        )


def test__collect_fields__order_mismatch_resolved():
    vampytest.assert_eq(
        collect_fields(
            type,
            (),
            {
                'id': UINT64,
                'pyon': UINT64,
            },
        ),
        collect_fields(
            type,
            (),
            {
                'pyon': UINT64,
                'id': UINT64,
            },
        ),
    )
