import vampytest

from ..data_base_field import DataBaseField, data_base_field_create
from ..data_type import DataType
from ..data_types import STRING


def test__data_base_field_create():
    name = 'nyan'
    data_type = STRING
    
    data_base_field = data_base_field_create(name, data_type)
    
    vampytest.assert_instance(data_base_field, DataBaseField)
    vampytest.assert_instance(data_base_field.data_type, DataType)
    vampytest.assert_instance(data_base_field.name, str)
    
    vampytest.assert_eq(data_base_field.name, name)
    vampytest.assert_is(data_base_field.data_type, data_type)
