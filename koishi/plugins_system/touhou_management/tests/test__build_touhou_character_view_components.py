import vampytest
from hata import Component, create_button, create_section, create_separator, create_text_display

from ...touhou_core_v2.tests.helpers import touhou_character_create

from ..component_building import build_touhou_character_view_components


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
        False,
        [
            create_text_display('# #5 Unknown'),
            create_separator(),
            create_section(
                create_text_display(
                    'System name: `nyan`'
                ),
                thumbnail = create_button(
                    'Edit',
                    custom_id = 'touhou_management.touhou_character.edit.5.1',
                    enabled = False,
                ),
            ),
            create_separator(),
            create_section(
                create_text_display(
                    'Flags: \\*none\\*'
                ),
                thumbnail = create_button(
                    'Edit',
                    custom_id = 'touhou_management.touhou_character.edit.5.2',
                    enabled = False,
                ),
            ),
            create_separator(),
            create_section(
                create_text_display(
                    'Family name: \\*none\\*\n'
                    'Given name: \\*none\\*\n'
                    'Secondary name: \\*none\\*'
                ),
                thumbnail = create_button(
                    'Edit',
                    custom_id = 'touhou_management.touhou_character.edit.5.3',
                    enabled = False,
                ),
            ),
            create_separator(),
            create_section(
                create_text_display(
                    'Auto-complete names: \\*none\\*'
                ),
                thumbnail = create_button(
                    'Edit',
                    custom_id = 'touhou_management.touhou_character.edit.5.4',
                    enabled = False,
                ),
            ),
            create_separator(),
            create_section(
                create_text_display(
                    'Safe-booru tags: \\*none\\*'
                ),
                thumbnail = create_button(
                    'Edit',
                    custom_id = 'touhou_management.touhou_character.edit.5.5',
                    enabled = False,
                ),
            ),
        ],
    )
    
    yield (
        touhou_character_1,
        True,
        [
            create_text_display('# #6 Komeiji no Koishi Pebble'),
            create_separator(),
            create_section(
                create_text_display(
                    'System name: `nyan`'
                ),
                thumbnail = create_button(
                    'Edit',
                    custom_id = 'touhou_management.touhou_character.edit.6.1',
                    enabled = True,
                ),
            ),
            create_separator(),
            create_section(
                create_text_display(
                    'Flags:\n'
                    '```\n'
                    '(0) family name references location ownership\n'
                    '```'
                ),
                thumbnail = create_button(
                    'Edit',
                    custom_id = 'touhou_management.touhou_character.edit.6.2',
                    enabled = True,
                ),
            ),
            create_separator(),
            create_section(
                create_text_display(
                    'Family name: `Komeiji`\n'
                    'Given name: `Koishi`\n'
                    'Secondary name: `Pebble`'
                ),
                thumbnail = create_button(
                    'Edit',
                    custom_id = 'touhou_management.touhou_character.edit.6.3',
                    enabled = True,
                ),
            ),
            create_separator(),
            create_section(
                create_text_display(
                    'Auto-complete names:\n'
                    '```\n'
                    'mindless\n'
                    'steam\n'
                    '```'
                ),
                thumbnail = create_button(
                    'Edit',
                    custom_id = 'touhou_management.touhou_character.edit.6.4',
                    enabled = True,
                ),
            ),
            create_separator(),
            create_section(
                create_text_display(
                    'Safe-booru tags:\n'
                    '```\n'
                    'Stone\n'
                    'Rock\n'
                    '```'
                ),
                thumbnail = create_button(
                    'Edit',
                    custom_id = 'touhou_management.touhou_character.edit.6.5',
                    enabled = True,
                ),
            ),
        ],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__build_touhou_character_view_components(touhou_character, edition_allowed):
    output = build_touhou_character_view_components(touhou_character, edition_allowed)
    
    vampytest.assert_instance(output, list)
    for element in output:
        vampytest.assert_instance(element, Component)
    
    return output
