__all__ = ()

from hata import (
    InteractionForm, TextInputStyle, create_button, create_label, create_section, create_separator, create_text_display,
    create_text_input
)

from ..touhou_core_v2 import TouhouCharacter, produce_touhou_character_name

from .constants import (
    TOUHOU_CHARACTER_EDIT_CATEGORY_AUTO_COMPLETE_NAMES, TOUHOU_CHARACTER_EDIT_CATEGORY_FLAGS,
    TOUHOU_CHARACTER_EDIT_CATEGORY_NAME, TOUHOU_CHARACTER_EDIT_CATEGORY_SAFE_BOORU_TAGS,
    TOUHOU_CHARACTER_EDIT_CATEGORY_SYSTEM_NAME, TOUHOU_CHARACTER_FLAGS_SHIFTS
)
from .custom_ids import CUSTOM_ID_TOUHOU_CHARACTER_EDIT_BUILDER


NONE = '\\*none\\*'


def _produce_touhou_character_view_header(touhou_character):
    yield '# #'
    yield str(touhou_character.id)
    yield ' '
    yield from produce_touhou_character_name(touhou_character)


def _produce_touhou_character_view_section_system_name(touhou_character):
    yield 'System name: `'
    yield touhou_character.system_name
    yield '`'


def _produce_touhou_character_view_section_flags(touhou_character):
    yield 'Flags:'
    
    flags = touhou_character.flags
    if not flags:
        yield ' '
        yield NONE
    
    else:
        yield '\n```'
        
        for shift, description in TOUHOU_CHARACTER_FLAGS_SHIFTS:
            if (flags >> shift) & 1:
                yield '\n('
                yield str(shift)
                yield ') '
                yield description
        
        yield '\n```'


def _produce_touhou_character_view_section_name(touhou_character):
    yield 'Family name: '
    family_name = touhou_character.family_name
    if family_name is None:
        yield NONE
    else:
        yield '`'
        yield family_name
        yield '`'
    
    yield '\nGiven name: '
    given_name = touhou_character.given_name
    if given_name is None:
        yield NONE
    else:
        yield '`'
        yield given_name
        yield '`'
    
    yield '\nSecondary name: '
    secondary_name = touhou_character.secondary_name
    if secondary_name is None:
        yield NONE
    else:
        yield '`'
        yield secondary_name
        yield '`'


def _produce_touhou_character_view_section_auto_complete_names(touhou_character):
    yield 'Auto-complete names:'
    
    auto_complete_names = touhou_character.auto_complete_names
    if auto_complete_names is None:
        yield ' '
        yield NONE
    
    else:
        yield '\n```'
        
        for auto_complete_name in auto_complete_names:
            yield '\n'
            yield auto_complete_name
        
        yield '\n```'


def _produce_touhou_character_view_section_safe_booru_tags(touhou_character):
    yield 'Safe-booru tags:'
    
    safe_booru_tags = touhou_character.safe_booru_tags
    if safe_booru_tags is None:
        yield ' '
        yield NONE
    
    else:
        yield '\n```'
        
        for safe_booru_tag in safe_booru_tags:
            yield '\n'
            yield safe_booru_tag
        
        yield '\n```'


def _produce_touhou_character_edit_form_flags_description():
    yield 'The available flags are the following:\n```'
    
    for shift, description in TOUHOU_CHARACTER_FLAGS_SHIFTS:
        yield '\n'
        yield str(shift)
        yield ' '
        yield description
    
    yield '\n```'


def _produce_touhou_character_edit_form_flags_listing(touhou_character):
    flags = touhou_character.flags
    yielded = False
    
    for shift, description in TOUHOU_CHARACTER_FLAGS_SHIFTS:
        if (flags >> shift) & 1:
            if yielded:
                yield '\n'
            else:
                yielded = True
            
            yield str(shift)
            yield ' '
            yield description


def _produce_touhou_character_edit_form_auto_complete_names_listing(touhou_character):
    auto_complete_names = touhou_character.auto_complete_names
    if (auto_complete_names is not None):
        yielded = False
        
        for auto_complete_name in auto_complete_names:
            if yielded:
                yield '\n'
            else:
                yielded = True
            
            yield auto_complete_name


def _produce_touhou_character_edit_form_safe_booru_tags_listing(touhou_character):
    safe_booru_tags = touhou_character.safe_booru_tags
    if (safe_booru_tags is not None):
        yielded = False
        
        for safe_booru_tag in safe_booru_tags:
            if yielded:
                yield '\n'
            else:
                yielded = True
            
            yield safe_booru_tag


def _produce_touhou_character_edit_form_header(touhou_character, category):
    yield '# Editing #'
    yield str(touhou_character.id)
    yield ' '
    yield from produce_touhou_character_name(touhou_character)
    yield '\'s '
    
    if category == TOUHOU_CHARACTER_EDIT_CATEGORY_SYSTEM_NAME:
        category_name = 'system name'
    elif category == TOUHOU_CHARACTER_EDIT_CATEGORY_FLAGS:
        category_name = 'flags'
    elif category == TOUHOU_CHARACTER_EDIT_CATEGORY_NAME:
        category_name = 'name'
    elif category == TOUHOU_CHARACTER_EDIT_CATEGORY_AUTO_COMPLETE_NAMES:
        category_name = 'auto-complete names'
    elif category == TOUHOU_CHARACTER_EDIT_CATEGORY_SAFE_BOORU_TAGS:
        category_name = 'safe-booru tags'
    else:
        category_name = 'unknown'
    yield category_name


def build_touhou_character_view_components(touhou_character, edition_allowed):
    """
    Builds touhou character view with options for edition.
    
    Attributes
    ----------
    touhou_character : ``TouhouCharacter``
    edition_allowed : `bool`
    
    Returns
    -------
    components : ``list<Component>``
    """
    components = []
    
    # Header
    components.append(create_text_display(''.join([*_produce_touhou_character_view_header(touhou_character)])))
    components.append(create_separator())
    
    # System name
    components.append(
        create_section(
            create_text_display(''.join([*_produce_touhou_character_view_section_system_name(touhou_character)])),
            thumbnail = create_button(
                'Edit',
                custom_id = CUSTOM_ID_TOUHOU_CHARACTER_EDIT_BUILDER(
                    touhou_character.id, TOUHOU_CHARACTER_EDIT_CATEGORY_SYSTEM_NAME
                ),
                enabled = edition_allowed,
            ),
        ),
    )
    components.append(create_separator())
    
    # Flags
    components.append(
        create_section(
            create_text_display(''.join([*_produce_touhou_character_view_section_flags(touhou_character)])),
            thumbnail = create_button(
                'Edit',
                custom_id = CUSTOM_ID_TOUHOU_CHARACTER_EDIT_BUILDER(
                    touhou_character.id, TOUHOU_CHARACTER_EDIT_CATEGORY_FLAGS
                ),
                enabled = edition_allowed,
            ),
        ),
    )
    components.append(create_separator())
    
    # Name
    components.append(
        create_section(
            create_text_display(''.join([*_produce_touhou_character_view_section_name(touhou_character)])),
            thumbnail = create_button(
                'Edit',
                custom_id = CUSTOM_ID_TOUHOU_CHARACTER_EDIT_BUILDER(
                    touhou_character.id, TOUHOU_CHARACTER_EDIT_CATEGORY_NAME
                ),
                enabled = edition_allowed,
            ),
        ),
    )
    components.append(create_separator())
    
    # Auto complete names
    components.append(
        create_section(
            create_text_display(''.join([*_produce_touhou_character_view_section_auto_complete_names(touhou_character)])),
            thumbnail = create_button(
                'Edit',
                custom_id = CUSTOM_ID_TOUHOU_CHARACTER_EDIT_BUILDER(
                    touhou_character.id, TOUHOU_CHARACTER_EDIT_CATEGORY_AUTO_COMPLETE_NAMES
                ),
                enabled = edition_allowed,
            ),
        ),
    )
    components.append(create_separator())
    
    # Safe booru tags
    components.append(
        create_section(
            create_text_display(''.join([*_produce_touhou_character_view_section_safe_booru_tags(touhou_character)])),
            thumbnail = create_button(
                'Edit',
                custom_id = CUSTOM_ID_TOUHOU_CHARACTER_EDIT_BUILDER(
                    touhou_character.id, TOUHOU_CHARACTER_EDIT_CATEGORY_SAFE_BOORU_TAGS
                ),
                enabled = edition_allowed,
            ),
        ),
    )
    
    return components


def build_touhou_character_edit_form(touhou_character, category):
    """
    Builds touhou character edition form.
    
    Attributes
    ----------
    touhou_character : ``TouhouCharacter``
    category : `int`
    
    Returns
    -------
    interaction_form : ``InteractionForm``
    """
    components = []
    components.append(create_text_display(
        ''.join([*_produce_touhou_character_edit_form_header(touhou_character, category)])
    ))
    
    # Add editable fields.
    if category == TOUHOU_CHARACTER_EDIT_CATEGORY_SYSTEM_NAME:
        components.append(create_label(
            'System name',
            None,
            create_text_input(
                custom_id = 'system_name',
                max_length = 100,
                min_length = 2,
                style = TextInputStyle.short,
                value = touhou_character.system_name,
            ),
        ))
    
    elif category == TOUHOU_CHARACTER_EDIT_CATEGORY_FLAGS:
        components.append(create_text_display(
            ''.join([*_produce_touhou_character_edit_form_flags_description()])
        ))
        components.append(create_label(
            'Flags',
            'Please start each line with their identifier, the text after them is ignored.',
            create_text_input(
                custom_id = 'flags',
                style = TextInputStyle.paragraph,
                value = ''.join([*_produce_touhou_character_edit_form_flags_listing(touhou_character)]),
            ),
        ))
    
    elif category == TOUHOU_CHARACTER_EDIT_CATEGORY_NAME:
        components.append(create_label(
            'Family name',
            None,
            create_text_input(
                custom_id = 'family_name',
                max_length = 100,
                style = TextInputStyle.short,
                value = touhou_character.family_name,
            ),
        ))
        components.append(create_label(
            'Given name',
            None,
            create_text_input(
                custom_id = 'given_name',
                max_length = 100,
                value = touhou_character.given_name,
                style = TextInputStyle.short,
            ),
        ))
        components.append(create_label(
            'Secondary name',
            None,
            create_text_input(
                custom_id = 'secondary_name',
                max_length = 100,
                style = TextInputStyle.short,
                value = touhou_character.secondary_name,
            ),
        ))
    
    elif category == TOUHOU_CHARACTER_EDIT_CATEGORY_AUTO_COMPLETE_NAMES:
        components.append(create_label(
            'Auto-complete names',
            'One on each line.',
            create_text_input(
                custom_id = 'auto_complete_names',
                style = TextInputStyle.paragraph,
                value = ''.join([*_produce_touhou_character_edit_form_auto_complete_names_listing(touhou_character)]),
            ),
        ))
    
    elif category == TOUHOU_CHARACTER_EDIT_CATEGORY_SAFE_BOORU_TAGS:    
        components.append(create_label(
            'Safe-booru tags',
            'One on each line.',
            create_text_input(
                custom_id = 'safe_booru_tags',
                style = TextInputStyle.paragraph,
                value = ''.join([*_produce_touhou_character_edit_form_safe_booru_tags_listing(touhou_character)]),
            ),
        ))
    
    else:
        components.append(create_text_display(
            'Non existing field category.'
        ))
    
    
    return InteractionForm(
        'Touhou character edition',
        components,
        custom_id = CUSTOM_ID_TOUHOU_CHARACTER_EDIT_BUILDER(touhou_character.id, category),
    )
