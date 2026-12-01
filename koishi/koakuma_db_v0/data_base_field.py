__all__ = ('DataBaseField', 'data_base_field_create')

from scarletio import RichType


class DataBaseField(metaclass = RichType, rich_type_feature_flags = ~0):
    """
    Represents a field of a data base.

    Attributes
    ----------
    name : `str`
        The field's name.
    
    data_type : ``DataType``
        Data type.
    """
    __slots__ = ('data_type', 'name')


def data_base_field_create(name, data_type):
    """
    Creates a nwe data base field.
    
    Parameters
    ----------
    name : `str`
        The field's name.
    
    data_type : ``DataType``
        Data type.
    
    Returns
    -------
    data_base_field : ``DataBaseField``
    """
    assert (name is not None) and (type(name) is str) and name
    data_base_field = object.__new__(DataBaseField)
    data_base_field.data_type = data_type
    data_base_field.name = name
    return data_base_field
