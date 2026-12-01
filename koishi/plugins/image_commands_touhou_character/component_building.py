__all__ = ()

from hata import create_text_display, create_media_gallery, create_button, create_row

from ...plugins_system.touhou_core_v2 import get_familiar_touhou_matches, produce_touhou_character_name

from .constants import EMOJI_NEW
from .custom_ids import CUSTOM_ID_TOUHOU_CHARACTER_BUILDER


def build_touhou_character_components(user_id, touhou_character, image_detail):
    """
    Builds a touhou character components.
    
    Parameters
    ----------
    touhou_character : ``TouhouCharacter``
    image_detail : ``ImageDetailBase``
    
    Returns
    -------
    components : ``list<Component>``
    """
    components = []
    
    # Title
    
    components.append(create_text_display(''.join([*produce_touhou_character_name(touhou_character)])))
    
    # Media
    
    components.append(create_media_gallery(image_detail.url))
    
    # Footer
    
    provider = image_detail.provider
    if (provider is not None):
        components.append(
            create_text_display(f'-# Image provided by {image_detail.provider!s}.')
        )
    
    # Control
    
    components.append(create_row(create_button(
        emoji = EMOJI_NEW,
        custom_id = CUSTOM_ID_TOUHOU_CHARACTER_BUILDER(user_id, touhou_character.id),
    )))
    
    return components


def produce_no_match_description(name):
    """
    Produces no match description.
    
    Parameters
    ----------
    name : `str`
    
    Yields
    ------
    part : `str`
    """
    yield 'No match.'
    
    touhou_characters = get_familiar_touhou_matches(name)
    if not touhou_characters:
        return
    
    yield '\n\nClose matches:'
    for index, (touhou_character, matched) in enumerate(touhou_characters, 1):
        yield '\n'
        yield str(index)
        yield '.: **'
        yield matched
        yield '**'
        
        built_name = ''.join([*produce_touhou_character_name(touhou_character)])
        if matched != built_name:
            yield ' ['
            yield built_name
            yield ']'
