__all__ = ()

from hata import attachment_request_create_regular_create
from hata.ext.slash import P

from ...bot_utils.constants import GUILD__SUPPORT, ROLE__SUPPORT__TESTER
from ...bots import COMMAND_CLIENT
from ...koakuma_db_v0 import (
    data_base_connected_ensure_clean, data_base_connected_entry_create, data_base_connected_entry_modify,
    data_base_connected_save
)

from ..touhou_core_v2 import (
    TOUHOU_CHARACTER_DATA_BASE, auto_complete_touhou_character_name, hook_depopulate_by, hook_populate_by,
    get_touhou_character_like
)

from .component_building import build_touhou_character_edit_form, build_touhou_character_view_components
from .constants import (
    FLAGS_MASK, TOUHOU_CHARACTER_EDIT_CATEGORY_AUTO_COMPLETE_NAMES, TOUHOU_CHARACTER_EDIT_CATEGORY_FLAGS,
    TOUHOU_CHARACTER_EDIT_CATEGORY_NAME, TOUHOU_CHARACTER_EDIT_CATEGORY_SAFE_BOORU_TAGS,
    TOUHOU_CHARACTER_EDIT_CATEGORY_SYSTEM_NAME
)
from .custom_ids import CUSTOM_ID_TOUHOU_CHARACTER_EDIT_PATTERN
from .helpers import (
    parse_flags_raw, parse_string_string_listing_raw, validate_name, validate_safe_booru_tag, validate_system_name
)
from .listing_building import build_touhou_character_listing_content

from config import MARISA_MODE


CATEGORY_TOUHOU_MANAGEMENT = COMMAND_CLIENT.interactions(
    None,
    name = 'touhou-management',
    guild = GUILD__SUPPORT,
)


@CATEGORY_TOUHOU_MANAGEMENT.interactions(
    name = 'character-view',
)
async def command_touhou_character_view(
    client,
    interaction_event,
    name: P('str', 'Who?', autocomplete = auto_complete_touhou_character_name),
):
    """
    Views the characters and allows editing it.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    name : str
    """
    while True:
        if not interaction_event.user.has_role(ROLE__SUPPORT__TESTER):
            error_message = f'{ROLE__SUPPORT__TESTER.name} only!'
            break
        
        touhou_character = get_touhou_character_like(name)
        if (touhou_character is None):
            error_message = 'Could match anyone.'
            break
        
        await client.interaction_response_message_create(
            interaction_event,
            components = build_touhou_character_view_components(touhou_character, MARISA_MODE),
        )
        return
    
    
    await client.interaction_response_message_create(
        interaction_event,
        allowed_mentions = None,
        content = error_message,
        show_for_invoking_user_only = True,
    )


@COMMAND_CLIENT.interactions(custom_id = CUSTOM_ID_TOUHOU_CHARACTER_EDIT_PATTERN)
async def handle_touhou_character_edit_component_interaction(
    client,
    interaction_event,
    entry_id,
    category,
):
    """
    Handles a touhou character edit component interaction.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    entry_id : `str`
    category : `str`
    """
    try:
        entry_id = int(entry_id, 16)
        category = int(category, 16)
    except ValueError:
        return
    
    while True:
        if not interaction_event.user.has_role(ROLE__SUPPORT__TESTER):
            error_message = f'{ROLE__SUPPORT__TESTER.name} only!'
            break
        
        if not MARISA_MODE:
            error_message = 'Editions are disabled.'
            break
        
        try:
            touhou_character = TOUHOU_CHARACTER_DATA_BASE.entries[entry_id]
        except KeyError:
            error_message = 'Unknown character.'
            break
        
        
        await client.interaction_form_send(
            interaction_event,
            build_touhou_character_edit_form(touhou_character, category),
        )
        return
    
    
    await client.interaction_component_acknowledge(
        interaction_event,
    )
    await client.interaction_followup_message_create(
        interaction_event,
        allowed_mentions = None,
        content = error_message,
        show_for_invoking_user_only = True,
    )


@COMMAND_CLIENT.interactions(custom_id = CUSTOM_ID_TOUHOU_CHARACTER_EDIT_PATTERN, target = 'form')
async def handle_touhou_character_edit_form_interaction(
    client,
    interaction_event,
    entry_id,
    category,
    *,
    system_name = None,
    flags_raw : 'flags' = None,
    family_name = None,
    given_name = None,
    secondary_name = None,
    auto_complete_names_raw : 'auto_complete_names' = None,
    safe_booru_tags_raw : 'safe_booru_tags' = None,
):
    """
    Handles a touhou form interaction.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    entry_id : `str`
    category : `str`
    system_name : `None | str`
    flags_raw : `str`
    family_name : `None | str`
    given_name : `None | str`
    secondary_name : `None | str`
    auto_complete_names_raw : `None | str`
    safe_booru_tags_raw : `None | str`
    """
    try:
        entry_id = int(entry_id, 16)
        category = int(category, 16)
    except ValueError:
        return
    
    while True:
        if not interaction_event.user.has_role(ROLE__SUPPORT__TESTER):
            error_message = f'{ROLE__SUPPORT__TESTER.name} only!'
            break
        
        if not MARISA_MODE:
            error_message = 'Editions are disabled.'
            break
        
        try:
            touhou_character = TOUHOU_CHARACTER_DATA_BASE.entries[entry_id]
        except KeyError:
            error_message = 'Unknown character.'
            break
        
        changes = []
        
        if category == TOUHOU_CHARACTER_EDIT_CATEGORY_SYSTEM_NAME:
            if system_name is None:
                error_message = 'System name cannot be empty.'
                break
            
            error_message = validate_system_name(system_name)
            if (error_message is not None):
                break
            
            for touhou_character in TOUHOU_CHARACTER_DATA_BASE.entries.values():
                if touhou_character.system_name == system_name:
                    error_message = 'There is already a touhou character with that system name.'
                    break
            else:
                error_message = None
            if (error_message is not None):
                break
            
            if touhou_character.system_name != system_name:
                changes.append(('system_name', system_name))
        
        elif category == TOUHOU_CHARACTER_EDIT_CATEGORY_FLAGS:
            if flags_raw is None:
                flags = 0
            else:
                flags = parse_flags_raw(flags_raw) & FLAGS_MASK
            
            if touhou_character.flags != flags:
                changes.append(('flags', flags))
        
        elif category == TOUHOU_CHARACTER_EDIT_CATEGORY_NAME:
            if (family_name is not None):
                error_message = validate_name('family name', family_name)
                if (error_message is not None):
                    break
            
            if (given_name is not None):
                error_message = validate_name('given name', given_name)
                if (error_message is not None):
                    break
            
            if (secondary_name is not None):
                error_message = validate_name('Secondary name', secondary_name)
                if (error_message is not None):
                    break
            
            if touhou_character.family_name != family_name:
                changes.append(('family_name', family_name))
            
            if touhou_character.given_name != given_name:
                changes.append(('given_name', given_name))
            
            if touhou_character.secondary_name != secondary_name:
                changes.append(('secondary_name', secondary_name))
        
        elif category == TOUHOU_CHARACTER_EDIT_CATEGORY_AUTO_COMPLETE_NAMES:
            if auto_complete_names_raw is None:
                auto_complete_names = None
            else:
                auto_complete_names = parse_string_string_listing_raw(auto_complete_names_raw)
                if (auto_complete_names is not None):
                    for auto_complete_name in auto_complete_names:
                        error_message = validate_name('auto-complete name', auto_complete_name)
                        if (error_message is not None):
                            break
                    else:
                        error_message = None
                    
                    if (error_message is not None):
                        break
            
            if touhou_character.auto_complete_names != auto_complete_names:
                changes.append(('auto_complete_names', auto_complete_names))
        
        elif category == TOUHOU_CHARACTER_EDIT_CATEGORY_SAFE_BOORU_TAGS:
            if safe_booru_tags_raw is None:
                safe_booru_tags = None
            else:
                safe_booru_tags = parse_string_string_listing_raw(safe_booru_tags_raw)
                if (safe_booru_tags is not None):
                    for safe_booru_tag in safe_booru_tags:
                        error_message = validate_safe_booru_tag(safe_booru_tag)
                        if (error_message is not None):
                            break
                    else:
                        error_message = None
                    
                    if (error_message is not None):
                        break
            
            if touhou_character.safe_booru_tags != safe_booru_tags:
                changes.append(('safe_booru_tags', safe_booru_tags))
            
        else:
            # No other case
            pass
        
        if changes:
            hook_depopulate_by(touhou_character)
            touhou_character = data_base_connected_entry_modify(TOUHOU_CHARACTER_DATA_BASE, touhou_character, changes)
            hook_populate_by(touhou_character)
            await data_base_connected_save(TOUHOU_CHARACTER_DATA_BASE)
        
        await client.interaction_component_message_edit(
            interaction_event,
            components = build_touhou_character_view_components(touhou_character, MARISA_MODE),
        )
        return
    
    
    await client.interaction_component_acknowledge(
        interaction_event,
    )
    await client.interaction_followup_message_create(
        interaction_event,
        allowed_mentions = None,
        content = error_message,
        show_for_invoking_user_only = True,
    )


def _touhou_character_sort_key(touhou_character):
    return touhou_character.id


@CATEGORY_TOUHOU_MANAGEMENT.interactions(
    name = 'character-list',
)
async def command_touhou_character_list(
    client,
    interaction_event,
):
    """
    Lists the touhou characters.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    """
    while True:
        if not interaction_event.user.has_role(ROLE__SUPPORT__TESTER):
            error_message = f'{ROLE__SUPPORT__TESTER.name} only!'
            break
        
        await client.interaction_application_command_acknowledge(
            interaction_event,
        )
        await client.interaction_response_message_edit(
            interaction_event,
            attachments = [
                attachment_request_create_regular_create(
                    'touhou_character_listing.txt',
                    build_touhou_character_listing_content(
                        sorted(TOUHOU_CHARACTER_DATA_BASE.entries.values(), key = _touhou_character_sort_key)
                    ),
                ),
            ],
        )
        return
    
    
    await client.interaction_response_message_create(
        interaction_event,
        allowed_mentions = None,
        content = error_message,
        show_for_invoking_user_only = True,
    )


@CATEGORY_TOUHOU_MANAGEMENT.interactions(
    name = 'character-create',
)
async def command_touhou_character_create(
    client,
    interaction_event,
    system_name: P('str', 'Define its system name.', min_length = 2, max_length = 100),
):
    """
    Creates a new touhou character.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    system_name : `str`
    """
    while True:
        if not interaction_event.user.has_role(ROLE__SUPPORT__TESTER):
            error_message = f'{ROLE__SUPPORT__TESTER.name} only!'
            break
        
        if not MARISA_MODE:
            error_message = 'Creations are disabled.'
            break
        
        error_message = validate_system_name(system_name)
        if (error_message is not None):
            break
        
        for touhou_character in TOUHOU_CHARACTER_DATA_BASE.entries.values():
            if touhou_character.system_name == system_name:
                error_message = 'There is already a touhou character with that system name.'
                break
        else:
            error_message = None
        if (error_message is not None):
            break
        
        touhou_character = data_base_connected_entry_create(TOUHOU_CHARACTER_DATA_BASE, (('system_name', system_name),))
        hook_populate_by(touhou_character)
        await data_base_connected_save(TOUHOU_CHARACTER_DATA_BASE)
        
        await client.interaction_response_message_create(
            interaction_event,
            components = build_touhou_character_view_components(touhou_character, MARISA_MODE),
        )
        return
    
    
    await client.interaction_response_message_create(
        interaction_event,
        allowed_mentions = None,
        content = error_message,
        show_for_invoking_user_only = True,
    )


@CATEGORY_TOUHOU_MANAGEMENT.interactions(
    name = 'character-clean',
)
async def command_touhou_character_clean(
    client,
    interaction_event,
):
    """
    Ensures that that the unallocated spaces are cleaned up with zero bytes.
    
    Parameters
    ----------
    client : ``Client``
    interaction_event : ``InteractionEvent``
    """
    while True:
        if not interaction_event.user.has_role(ROLE__SUPPORT__TESTER):
            error_message = f'{ROLE__SUPPORT__TESTER.name} only!'
            break
        
        data_base_connected_ensure_clean(TOUHOU_CHARACTER_DATA_BASE)
        await data_base_connected_save(TOUHOU_CHARACTER_DATA_BASE)
        
        await client.interaction_response_message_create(
            interaction_event,
            content = 'Spaces cleaned up, filled with zero bytes.',
        )
        return
    
    
    await client.interaction_response_message_create(
        interaction_event,
        allowed_mentions = None,
        content = error_message,
        show_for_invoking_user_only = True,
    )

