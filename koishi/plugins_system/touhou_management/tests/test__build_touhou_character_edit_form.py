import vampytest
from hata import InteractionForm, TextInputStyle, create_label, create_text_display, create_text_input

from ...touhou_core_v2.tests.helpers import touhou_character_create

from ..component_building import build_touhou_character_edit_form
from ..constants import (
    TOUHOU_CHARACTER_EDIT_CATEGORY_AUTO_COMPLETE_NAMES, TOUHOU_CHARACTER_EDIT_CATEGORY_FLAGS,
    TOUHOU_CHARACTER_EDIT_CATEGORY_NAME, TOUHOU_CHARACTER_EDIT_CATEGORY_SAFE_BOORU_TAGS,
    TOUHOU_CHARACTER_EDIT_CATEGORY_SYSTEM_NAME
)


def _iter_options():
    touhou_character_0 = touhou_character_create(
        5,
        'nyan',
        0,
        None,
        None,
        None,
        None,
        None,
    )
    
    touhou_character_1 = touhou_character_create(
        6,
        'nyan',
        1,
        'Komeiji',
        'Koishi',
        'Pebble',
        (
            'mindless',
            'steam',
        ),
        (
            'Stone',
            'Rock',
        ),
    )
    
    yield (
        touhou_character_0,
        TOUHOU_CHARACTER_EDIT_CATEGORY_SYSTEM_NAME,
        InteractionForm(
            'Touhou character edition',
            [
                create_text_display(
                    '# Editing #5 Unknown\'s system name'
                ),
                create_label(
                    'System name',
                    None,
                    create_text_input(
                        custom_id = 'system_name',
                        max_length = 100,
                        min_length = 2,
                        style = TextInputStyle.short,
                        value = 'nyan',
                    ),
                ),
            ],
            custom_id = f'touhou_management.touhou_character.edit.5.1',
        ),
    )
    
    yield (
        touhou_character_1,
        TOUHOU_CHARACTER_EDIT_CATEGORY_SYSTEM_NAME,
        InteractionForm(
            'Touhou character edition',
            [
                create_text_display(
                    '# Editing #6 Komeiji no Koishi Pebble\'s system name'
                ),
                create_label(
                    'System name',
                    None,
                    create_text_input(
                        custom_id = 'system_name',
                        max_length = 100,
                        min_length = 2,
                        style = TextInputStyle.short,
                        value = 'nyan',
                    ),
                ),
            ],
            custom_id =  f'touhou_management.touhou_character.edit.6.1',
        ),
    )
    
    yield (
        touhou_character_0,
        TOUHOU_CHARACTER_EDIT_CATEGORY_FLAGS,
        InteractionForm(
            'Touhou character edition',
            [
                create_text_display(
                    '# Editing #5 Unknown\'s flags'
                ),
                create_text_display(
                    'The available flags are the following:\n'
                    '```\n'
                    '0 family name references location ownership\n'
                    '1 secondary name at middle\n'
                    '```'
                ),
                create_label(
                    'Flags',
                    'Please start each line with their identifier, the text after them is ignored.',
                    create_text_input(
                        custom_id = 'flags',
                        style = TextInputStyle.paragraph,
                        value = None,
                    ),
                ),
            ],
            custom_id = f'touhou_management.touhou_character.edit.5.2',
        ),
    )
    
    yield (
        touhou_character_1,
        TOUHOU_CHARACTER_EDIT_CATEGORY_FLAGS,
        InteractionForm(
            'Touhou character edition',
            [
                create_text_display(
                    '# Editing #6 Komeiji no Koishi Pebble\'s flags'
                ),
                create_text_display(
                    'The available flags are the following:\n'
                    '```\n'
                    '0 family name references location ownership\n'
                    '1 secondary name at middle\n'
                    '```'
                ),
                create_label(
                    'Flags',
                    'Please start each line with their identifier, the text after them is ignored.',
                    create_text_input(
                        custom_id = 'flags',
                        style = TextInputStyle.paragraph,
                        value = (
                            '0 family name references location ownership'
                        ),
                    ),
                ),
            ],
            custom_id = f'touhou_management.touhou_character.edit.6.2',
        ),
    )
    
    yield (
        touhou_character_0,
        TOUHOU_CHARACTER_EDIT_CATEGORY_NAME,
        InteractionForm(
            'Touhou character edition',
            [
                create_text_display(
                    '# Editing #5 Unknown\'s name'
                ),
                create_label(
                    'Family name',
                    None,
                    create_text_input(
                        custom_id = 'family_name',
                        max_length = 100,
                        style = TextInputStyle.short,
                        value = None,
                    ),
                ),
                create_label(
                    'Given name',
                    None,
                    create_text_input(
                        custom_id = 'given_name',
                        max_length = 100,
                        style = TextInputStyle.short,
                        value = None,
                    ),
                ),
                create_label(
                    'Secondary name',
                    None,
                    create_text_input(
                        custom_id = 'secondary_name',
                        max_length = 100,
                        style = TextInputStyle.short,
                        value = None,
                    ),
                ),
            ],
            custom_id = f'touhou_management.touhou_character.edit.5.3',
        ),
    )
    
    yield (
        touhou_character_1,
        TOUHOU_CHARACTER_EDIT_CATEGORY_NAME,
        InteractionForm(
            'Touhou character edition',
            [
                create_text_display(
                    '# Editing #6 Komeiji no Koishi Pebble\'s name'
                ),
                create_label(
                    'Family name',
                    None,
                    create_text_input(
                        custom_id = 'family_name',
                        max_length = 100,
                        style = TextInputStyle.short,
                        value = 'Komeiji',
                    ),
                ),
                create_label(
                    'Given name',
                    None,
                    create_text_input(
                        custom_id = 'given_name',
                        max_length = 100,
                        style = TextInputStyle.short,
                        value = 'Koishi',
                    ),
                ),
                create_label(
                    'Secondary name',
                    None,
                    create_text_input(
                        custom_id = 'secondary_name',
                        max_length = 100,
                        style = TextInputStyle.short,
                        value = 'Pebble',
                    ),
                ),
            ],
            custom_id = f'touhou_management.touhou_character.edit.6.3',
        ),
    )
    
    yield (
        touhou_character_0,
        TOUHOU_CHARACTER_EDIT_CATEGORY_AUTO_COMPLETE_NAMES,
        InteractionForm(
            'Touhou character edition',
            [
                create_text_display(
                    '# Editing #5 Unknown\'s auto-complete names'
                ),
                create_label(
                    'Auto-complete names',
                    'One on each line.',
                    create_text_input(
                        custom_id = 'auto_complete_names',
                        style = TextInputStyle.paragraph,
                        value = None,
                    ),
                ),
            ],
            custom_id = f'touhou_management.touhou_character.edit.5.4',
        ),
    )
    
    yield (
        touhou_character_1,
        TOUHOU_CHARACTER_EDIT_CATEGORY_AUTO_COMPLETE_NAMES,
        InteractionForm(
            'Touhou character edition',
            [
                create_text_display(
                    '# Editing #6 Komeiji no Koishi Pebble\'s auto-complete names'
                ),
                create_label(
                    'Auto-complete names',
                    'One on each line.',
                    create_text_input(
                        custom_id = 'auto_complete_names',
                        style = TextInputStyle.paragraph,
                        value = (
                            'mindless\n'
                            'steam'
                        ),
                    ),
                ),
            ],
            custom_id =  f'touhou_management.touhou_character.edit.6.4',
        ),
    )
    
    yield (
        touhou_character_0,
        TOUHOU_CHARACTER_EDIT_CATEGORY_SAFE_BOORU_TAGS,
        InteractionForm(
            'Touhou character edition',
            [
                create_text_display(
                    '# Editing #5 Unknown\'s safe-booru tags'
                ),
                create_label(
                    'Safe-booru tags',
                    'One on each line.',
                    create_text_input(
                        custom_id = 'safe_booru_tags',
                        style = TextInputStyle.paragraph,
                        value = None,
                    ),
                ),
            ],
            custom_id = f'touhou_management.touhou_character.edit.5.5',
        ),
    )
    
    yield (
        touhou_character_1,
        TOUHOU_CHARACTER_EDIT_CATEGORY_SAFE_BOORU_TAGS,
        InteractionForm(
            'Touhou character edition',
            [
                create_text_display(
                    '# Editing #6 Komeiji no Koishi Pebble\'s safe-booru tags'
                ),
                create_label(
                    'Safe-booru tags',
                    'One on each line.',
                    create_text_input(
                        custom_id = 'safe_booru_tags',
                        style = TextInputStyle.paragraph,
                        value = (
                            'Stone\n'
                            'Rock'
                        ),
                    ),
                ),
            ],
            custom_id =  f'touhou_management.touhou_character.edit.6.5',
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__build_touhou_character_edit_form(touhou_character, category):
    output = build_touhou_character_edit_form(touhou_character, category)
    vampytest.assert_instance(output, InteractionForm)
    return output
