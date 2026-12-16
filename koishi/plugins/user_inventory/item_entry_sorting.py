__all__ = ()

from ..user_settings_core import (
    USER_SETTINGS_INVENTORY_SORT_BY_VALUE_AMOUNT, USER_SETTINGS_INVENTORY_SORT_BY_VALUE_CUMULATIVE_VALUE,
    USER_SETTINGS_INVENTORY_SORT_BY_VALUE_CUMULATIVE_WEIGHT, USER_SETTINGS_INVENTORY_SORT_BY_VALUE_NAME,
    USER_SETTINGS_INVENTORY_SORT_BY_VALUE_TYPE, USER_SETTINGS_INVENTORY_SORT_BY_VALUE_VALUE,
    USER_SETTINGS_INVENTORY_SORT_BY_VALUE_WEIGHT,
)


def sort_function_by_name(item_entry):
    """
    By name sort key getter.
    
    Parameters
    ----------
    item_entry : ``ItemEntry``
        Item entry to get sort key of.
    
    Returns
    -------
    sort_key : `str`
    """
    return item_entry.item.name


def sort_function_by_amount(item_entry):
    """
    By amount sort key getter.
    
    Parameters
    ----------
    item_entry : ``ItemEntry``
        Item entry to get sort key of.
    
    Returns
    -------
    sort_key : `int`
    """
    return item_entry.amount


def sort_function_by_value(item_entry):
    """
    By value sort key getter.
    
    Parameters
    ----------
    item_entry : ``ItemEntry``
        Item entry to get sort key of.
    
    Returns
    -------
    sort_key : `int`
    """
    return item_entry.item.value


def sort_function_by_weight(item_entry):
    """
    By weight sort key getter.
    
    Parameters
    ----------
    item_entry : ``ItemEntry``
        Item entry to get sort key of.
    
    Returns
    -------
    sort_key : `int`
    """
    return item_entry.item.weight


def sort_function_by_type(item_entry):
    """
    By type (flags) sort key getter.
    
    Parameters
    ----------
    item_entry : ``ItemEntry``
        Item entry to get sort key of.
    
    Returns
    -------
    sort_key : `int`
    """
    return item_entry.item.flags


def sort_function_by_cumulative_value(item_entry):
    """
    By cumulative value (amount * value) sort key getter.
    
    Parameters
    ----------
    item_entry : ``ItemEntry``
        Item entry to get sort key of.
    
    Returns
    -------
    sort_key : `int`
    """
    return item_entry.amount * item_entry.item.value


def sort_function_by_cumulative_weight(item_entry):
    """
    By cumulative weight (amount * value) sort key getter.
    
    Parameters
    ----------
    item_entry : ``ItemEntry``
        Item entry to get sort key of.
    
    Returns
    -------
    sort_key : `int`
    """
    return item_entry.amount * item_entry.item.weight


SORT_FUNCTION_DEFAULT = sort_function_by_name
SORT_FUNCTIONS = {
    USER_SETTINGS_INVENTORY_SORT_BY_VALUE_NAME : sort_function_by_name,
    USER_SETTINGS_INVENTORY_SORT_BY_VALUE_AMOUNT : sort_function_by_amount,
    USER_SETTINGS_INVENTORY_SORT_BY_VALUE_VALUE : sort_function_by_value,
    USER_SETTINGS_INVENTORY_SORT_BY_VALUE_WEIGHT : sort_function_by_weight,
    USER_SETTINGS_INVENTORY_SORT_BY_VALUE_TYPE : sort_function_by_type,
    USER_SETTINGS_INVENTORY_SORT_BY_VALUE_CUMULATIVE_VALUE : sort_function_by_cumulative_value,
    USER_SETTINGS_INVENTORY_SORT_BY_VALUE_CUMULATIVE_WEIGHT : sort_function_by_cumulative_weight,
}
