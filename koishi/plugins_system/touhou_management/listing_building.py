__all__ = ()

from ..touhou_core_v2 import produce_touhou_character_name

from .constants import TOUHOU_CHARACTER_FLAGS_SHIFTS


LISTING_HEADER = header = (
    (
        'Built name',
        'Id',
        'System name',
    ),
    (
        'Flags',
    ),
    (
        'Family name',
        'Given name',
        'Secondary name',
    ),
    (
        'Auto-complete names',
    ),
    (
        'Safe-booru tags',
    ),
)


# At discord specials are 5 / 3 length
# At terminal they are 2 /  length tho.
# At pycharm 19 to 30 ...
def _length_with_unicode(string):
    special = 0
    
    for character in string:
        value = ord(character)
        special += (value > 12200 and value < 12600) or (value > 19800 and value < 41000)
    
    return len(string) + special


def _produce_column(column_lengths, column):
    line_count = 0
    for field in column:
        if field is None:
            continue
        
        line_count = max(line_count, len(field))
    
    for line_index in range(line_count):
        for row_index in range(5):
            if row_index:
                yield '|'
            
            field = column[row_index]
            field_length = column_lengths[row_index]
            
            if (field is None) or (line_index >= len(field)):
                if row_index != 4:
                    yield ' ' * (field_length + 1 + (1 if row_index else 0))
                continue
            
            if row_index:
                yield ' '
            line = field[line_index]
            yield line
            
            if row_index != 4:
                yield ' ' * (field_length - (_length_with_unicode if row_index == 3 else len)(line) + 1)
        
        yield '\n'


def _produce_separator(column_lengths, character):
    for row_index in range(5):
        if row_index:
            yield '+'
        
        yield character * (column_lengths[row_index] + 2 - ((row_index == 0) or (row_index == 4)))
    
    yield '\n'


def build_touhou_character_listing_content(touhou_character_listing):
    """
    Builds touhou character listing content.
    
    Parameters
    ----------
    touhou_character_listing : ``list<TouhouCharacter>``
    
    Returns
    -------
    content : `str`
    """
    rows = []
    
    for touhou_character in touhou_character_listing:
        field_core = (
            ''.join([*produce_touhou_character_name(touhou_character)]),
            str(touhou_character.id),
            touhou_character.system_name,
        )
        
        flags = touhou_character.flags
        if not flags:
            field_flags = None
        else:
            field_flags = (*(flag_name for shift, flag_name in TOUHOU_CHARACTER_FLAGS_SHIFTS if (flags >> shift) & 1),)
        
        family_name = touhou_character.family_name
        given_name = touhou_character.given_name
        secondary_name = touhou_character.secondary_name
        if (family_name is None) and (given_name is None) and (secondary_name is None):
            field_name = None
        
        else:
            if family_name is None:
                family_name = ''
            
            if given_name is None:
                given_name = ''
            
            if secondary_name is None:
                secondary_name = ''
            
            field_name = (
                family_name,
                given_name,
                secondary_name,
            )
        
        rows.append((
            field_core,
            field_flags,
            field_name,
            touhou_character.auto_complete_names,
            touhou_character.safe_booru_tags,
        ))
    
    column_lengths = []
    
    for index in range(5):
        length = 0
        for line in LISTING_HEADER[index]:
            length = max(length, len(line))
        
        for row in rows:
            field = row[index]
            if (field is None):
                continue
            
            for line in field:
                length = max(length, (_length_with_unicode if row == 3 else len)(line))
        
        column_lengths.append(length)
    
    column_lengths = tuple(column_lengths)
    
    parts = [*_produce_column(column_lengths, LISTING_HEADER), *_produce_separator(column_lengths, '=')]
    
    for row_index in range(len(rows)):
        if row_index:
            parts.extend(_produce_separator(column_lengths, '-'))
        
        parts.extend(_produce_column(column_lengths, rows[row_index]))
    
    return ''.join(parts)
