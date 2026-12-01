from ...touhou_core_v2 import TouhouCharacter


def touhou_character_create(
    entry_id, system_name, flags, family_name, given_name, secondary_name, auto_complete_names, safe_booru_tags):
    values = [0, 0]
    
    for field in TouhouCharacter.__fields__:
        field_name = field.name
        if field_name == 'id':
            value = entry_id
        elif field_name == 'system_name':
            value = system_name
        elif field_name == 'flags':
            value = flags
        elif field_name == 'family_name':
            value = family_name
        elif field_name == 'given_name':
            value = given_name
        elif field_name == 'secondary_name':
            value = secondary_name
        elif field_name == 'auto_complete_names':
            value = auto_complete_names
        elif field_name == 'safe_booru_tags':
            value = safe_booru_tags
        else:
            raise RuntimeError(f'Unfulfilled field: {field_name}')
    
        values.append(value)
    
    return tuple.__new__(TouhouCharacter, values)
