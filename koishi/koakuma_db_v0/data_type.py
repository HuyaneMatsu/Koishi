__all__ = ('DataType', 'data_type_create')

from scarletio import RichType


class DataType(metaclass = RichType, rich_type_feature_flags = ~0):
    """
    Represents a data type.
    
    Attributes
    ----------
    get_length : `FunctionType`
        Length getter.
    
    id : `int`
        The data type's identifier.
    
    name : `str`
        The data type's name.
    
    producer : `FunctionType`
        Serialiser function.
    
    reader : `FunctionType`
        Reader function.
    
    type_representation : `type`
        What type does this data type represents.
    
    type_representation_nullable : `bool`
        Whether ``.type_representation`` is nullable.
    
    type_representation_wrapped_into_list : `bool`
        Whether the represented type is wrapped into a list.
    """
    __slots__ = (
        'get_length', 'id', 'name', 'producer', 'reader', 'type_representation', 'type_representation_nullable',
        'type_representation_wrapped_into_list',
    )


def data_type_create(
    data_type_id,
    name,
    type_representation,
    type_representation_nullable,
    type_representation_wrapped_into_list,
    reader,
    producer,
    get_length,
):
    """
    Creates a new data type.
    
    Parameters
    ----------
    data_type_id : `int`
        The data type's identifier.
    
    name : `str`
        The data type's name.
    
    type_representation : `type`
        What type does this data type represents.
    
    type_representation_nullable : `bool`
        Whether ``.type_representation`` is nullable.
    
    type_representation_wrapped_into_list : `bool`
        Whether the represented type is wrapped into a list.
    
    reader : `FunctionType`
        Reader function.
    
    producer : `FunctionType`
        Serialiser function.
    
    get_length : `FunctionType`
        Length getter.
    
    Returns
    -------
    data_type : ``DataType``
    """
    data_type = object.__new__(DataType)
    data_type.id = data_type_id
    data_type.get_length = get_length
    data_type.name = name
    data_type.producer = producer
    data_type.reader = reader
    data_type.type_representation = type_representation
    data_type.type_representation_nullable = type_representation_nullable
    data_type.type_representation_wrapped_into_list = type_representation_wrapped_into_list
    return data_type
