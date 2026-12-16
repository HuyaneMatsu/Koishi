__all__ = ()

from ..unit_core import produce_kilogram, produce_kilogram_ratio
from ..user_settings_core import USER_SETTINGS_INVENTORY_SORT_BY_PARTS, USER_SETTINGS_INVENTORY_SORT_ORDER_PARTS


def produce_inventory_header(user, guild_id, page_index, sort_by, sort_order, weight, capacity):
    """
    Builds inventory embed.
    
    This function is an iterable generator.
    
    Parameters
    ----------
    user : ``ClientUserBase``
        The user who's inventory is being rendered.
    
    guild_id : `int`
        The local guild's identifier.
    
    page_index : `int`
        The current page's index.
    
    sort_by : `int`
        Identifier to determine how item entries should be sorted.
    
    sort_order : `int`
        Identifier to determine sorting order.
    
    weight : `int`
        The weight of the inventory.
    
    capacity : `int`
        Inventory capacity.
    
    Yields
    ------
    part : `str`
    """
    yield '# '
    yield user.name_at(guild_id)
    yield '\'s inventory\n\nPage: '
    yield str(page_index + 1)
    yield '; Sort by: '
    for value, name in USER_SETTINGS_INVENTORY_SORT_BY_PARTS:
        if value == sort_by:
            break
    else:
        name = 'unknown'
    yield name
    yield '; Sort order: '
    for value, name in USER_SETTINGS_INVENTORY_SORT_ORDER_PARTS:
        if value == sort_order:
            break
    else:
        name = 'unknown'
    yield name
    yield '\nWeight: '
    yield from produce_kilogram_ratio(weight, capacity)


def produce_inventory_description(item_entries):
    """
    Produces inventory description.
    
    This function is an iterable generator.
    
    Parameters
    ----------
    item_entries : `list<ItemEntry>`
        Item entries to render.
    
    Yields
    ------
    part : `str`
    """
    item_added = False
    
    for item_entry in item_entries:
        if item_added:
            yield '\n'
        else:
            item_added = True
        
        item = item_entry.item
        emoji = item.emoji
        if (emoji is not None):
            yield emoji.as_emoji
            yield ' '
        
        yield item.name
        yield ' x'
        
        amount = item_entry.amount
        
        yield str(amount)
        
        yield ' ('
        yield from produce_kilogram(amount * item.weight)
        yield ')'
